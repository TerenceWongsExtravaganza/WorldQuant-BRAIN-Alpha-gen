---
dataset_id: "analyst_revision_horizons"
dataset_name: "Multi Horizon Analyst Revision Signals"
category: "Model"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 1095
generated_at: "2026-07-23T16:54:03+08:00"
---

# Multi Horizon Analyst Revision Signals (`analyst_revision_horizons`) data fields

**Category:** Model

This dataset provides decomposed analyst revision signals across short, medium, and long time horizons, derived from a comprehensive analyst revision-based stock ranking model. By applying advanced signal processing techniques, it extracts horizon-specific components from a wide array of analyst-driven metrics, such as earnings estimate changes, recommendation shifts, and predicted surprises. The resulting fields enable researchers and investors to isolate and analyze the impact of analyst sentiment and estimate revisions over different time frames, enhancing the ability to identify timely alpha opportunities and anticipate price movements driven by changes in analyst outlook. This multi-horizon approach is particularly valuable for constructing and testing trading strategies that are sensitive to the timing and persistence of analyst-driven signals.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 1,095
- Users: 23
- Alphas generated: 42
- Coverage: 0.941 (94.10%)
- Value score: 7

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `actual_earnings_last_quarter_long`

Actual earnings reported for the most recent quarter; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9702 (97.02%)
- Value score: Not reported

### `actual_earnings_last_quarter_long_term`

Actual earnings for the most recent quarter, long-horizon version

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9628 (96.28%)
- Value score: Not reported

### `actual_earnings_last_quarter_medium_2`

Reported earnings for the most recent fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9702 (97.02%)
- Value score: Not reported

### `actual_earnings_last_quarter_medium_term`

Actual reported earnings for the last fiscal quarter, on the medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9628 (96.28%)
- Value score: Not reported

### `actual_earnings_last_quarter_short_2`

Reported earnings for the most recent fiscal quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9702 (97.02%)
- Value score: Not reported

### `actual_earnings_last_quarter_short_term`

Actual earnings for the most recent quarter, short-horizon version

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9628 (96.28%)
- Value score: Not reported

### `actual_earnings_last_year_long_2`

Reported earnings for the most recent fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9712 (97.12%)
- Value score: Not reported

### `actual_earnings_last_year_long_term`

Actual reported earnings for the most recent fiscal year, over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9638 (96.38%)
- Value score: Not reported

### `actual_earnings_last_year_medium`

Actual reported earnings for the most recent fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9712 (97.12%)
- Value score: Not reported

### `actual_earnings_last_year_medium_term`

Reported earnings for the most recent fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9638 (96.38%)
- Value score: Not reported

### `actual_earnings_last_year_short`

Actual earnings (typically EPS) reported for the most recent fiscal year; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9712 (97.12%)
- Value score: Not reported

### `actual_earnings_last_year_short_term`

Actual reported earnings for the most recent fiscal year, over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9638 (96.38%)
- Value score: Not reported

### `actual_ebitda_last_quarter_long_term_2`

Reported EBITDA for the most recent fiscal quarter, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7791 (77.91%)
- Value score: Not reported

### `actual_ebitda_last_quarter_medium_term_2`

Actual reported EBITDA for the last reported quarter; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7791 (77.91%)
- Value score: Not reported

### `actual_ebitda_last_quarter_short_2`

Actual EBITDA reported for the last fiscal quarter; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7791 (77.91%)
- Value score: Not reported

### `actual_ebitda_last_year_long`

Actual reported EBITDA for the most recent fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7999 (79.99%)
- Value score: Not reported

### `actual_ebitda_last_year_medium`

Actual EBITDA reported for the most recent fiscal year; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7999 (79.99%)
- Value score: Not reported

### `actual_ebitda_last_year_short`

Actual EBITDA reported for the most recent fiscal year; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7999 (79.99%)
- Value score: Not reported

### `actual_revenue_last_quarter_long_term_2`

Actual reported revenue for the last reported quarter; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9672 (96.72%)
- Value score: Not reported

### `actual_revenue_last_quarter_medium`

Actual reported revenue for the most recent fiscal quarter, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9672 (96.72%)
- Value score: Not reported

### `actual_revenue_last_quarter_short`

Actual reported revenue for the most recent fiscal quarter, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9672 (96.72%)
- Value score: Not reported

### `actual_revenue_last_year_long_2`

Actual revenue reported for the last fiscal year; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9699 (96.99%)
- Value score: Not reported

### `actual_revenue_last_year_medium`

Actual reported revenue for the last fiscal year; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9699 (96.99%)
- Value score: Not reported

### `actual_revenue_last_year_short_2`

Reported revenue for the most recent fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9699 (96.99%)
- Value score: Not reported

### `actual_vs_predicted_surprise_pct_annual_earnings_long`

Percentage difference between actual and predicted earnings for the last fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9694 (96.94%)
- Value score: Not reported

### `actual_vs_predicted_surprise_pct_annual_revenue_medium`

Percentage difference between actual and predicted revenue for the last fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9657 (96.57%)
- Value score: Not reported

### `actual_vs_predicted_surprise_pct_annual_revenue_short`

Percentage difference between actual and predicted revenue for the last fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9657 (96.57%)
- Value score: Not reported

### `actual_vs_predicted_surprise_pct_quarterly_revenue_long`

Percentage difference between actual and predicted revenue for the last fiscal quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.961 (96.10%)
- Value score: Not reported

### `analyst_count_decrease_estimate_quarter_short`

Number of analysts who lowered their earnings estimates for the current quarter over the last 7 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_ebitda_30d_short`

Count of unique analysts who lowered their estimate for current fiscal year (FY1) EBITDA over the past 30 calendar days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_ebitda_7d_long`

Count of analysts who lowered FY1 EBITDA estimates over the past 7 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_eps_14d_long_2`

Count of analysts who lowered their estimates for current fiscal year (FY1) earnings over the last 14 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_eps_14d_medium_2`

Count of analysts who lowered FY1 earnings estimates over the past 14 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_eps_14d_short`

Count of analysts who lowered their estimates for current fiscal year (FY1) earnings over the last 14 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_eps_30d_long`

Count of analysts who lowered their estimates for current fiscal year (FY1) earnings over the last 30 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_eps_30d_medium`

Count of analysts who lowered their estimates for current fiscal year (FY1) earnings over the last 30 days, medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_eps_7d_long`

Count of analysts who lowered their estimates for current fiscal year (FY1) earnings over the last 7 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_revenue_14d_long`

Count of analysts who lowered FY1 revenue estimates over the past 14 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_revenue_30d_medium`

Count of unique analysts who lowered their estimate for current fiscal year (FY1) revenue over the past 30 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_revenue_7d_medium`

Count of analysts who lowered their estimates for current fiscal year (FY1) revenue over the last 7 days, medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_annual_revenue_7d_short`

Count of unique analysts who lowered their estimate for current fiscal year (FY1) revenue over the past 7 calendar days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_ebitda_30d_medium`

Count of analysts who lowered FQ2 EBITDA estimates over the past 30 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_ebitda_7d_short`

Count of analysts who lowered their estimates for next fiscal quarter (FQ2) EBITDA over the last 7 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_eps_14d_long`

Count of analysts who lowered FQ2 earnings estimates over the past 14 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_eps_14d_medium`

Count of analysts who lowered FQ2 earnings estimates over the past 14 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_eps_30d_long`

Count of analysts who lowered FQ2 earnings estimates over the past 30 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_eps_30d_short`

Count of analysts who lowered FQ2 earnings estimates over the past 30 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_eps_7d_long`

Count of analysts who lowered their estimates for next fiscal quarter (FQ2) earnings over the last 7 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_eps_7d_medium`

Count of unique analysts who lowered their estimate for next fiscal quarter (FQ2) earnings over the past 7 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_eps_7d_short`

Count of analysts who lowered their estimates for next fiscal quarter (FQ2) earnings over the last 7 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_revenue_14d_long`

Number of analysts who lowered their revenue estimates for the next quarter over the past 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_revenue_30d_long`

Count of distinct analysts who lowered their estimate for next fiscal quarter (FQ2) revenue over the trailing 30 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_revenue_30d_short`

Count of analysts who lowered FQ2 revenue estimates over the past 30 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_next_quarter_revenue_7d_short`

Count of analysts who lowered FQ2 revenue estimates over the past 7 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_ebitda_14d_medium`

Count of analysts who lowered their estimates for current fiscal quarter (FQ1) EBITDA over the last 14 days, medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_ebitda_14d_short`

Count of unique analysts who lowered their estimate for current fiscal quarter (FQ1) EBITDA over the past 14 calendar days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_ebitda_30d_short`

Count of distinct analysts who lowered their estimate for current fiscal quarter (FQ1) EBITDA over the trailing 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_eps_14d_short`

Count of analysts who lowered FQ1 earnings estimates over the past 14 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_eps_30d_long_2`

Count of analysts who lowered FQ1 earnings estimates over the past 30 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_eps_30d_medium`

Count of analysts who lowered current fiscal quarter (FQ1) earnings estimates over the past 30 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_eps_7d_long`

Number of analysts who lowered their earnings per share estimates for the current quarter over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_revenue_30d_medium`

Count of unique analysts who lowered their estimate for current fiscal quarter (FQ1) revenue over the past 30 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_decreasing_quarterly_revenue_7d_short`

Count of analysts who decreased their current fiscal quarter (FQ1) revenue estimates over the last 7 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_ebitda_14d_long`

Count of analysts who raised their estimates for current fiscal year (FY1) EBITDA over the last 14 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_ebitda_14d_medium`

Count of analysts who increased their current fiscal year (FY1) EBITDA estimates over the last 14 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_ebitda_30d_short`

Count of analysts who raised their estimates for current fiscal year (FY1) EBITDA over the last 30 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_ebitda_7d_medium`

Count of analysts who raised FY1 EBITDA estimates over the past 7 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_ebitda_7d_short`

Count of analysts who raised their estimates for current fiscal year (FY1) EBITDA over the last 7 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_eps_14d_long_3`

Number of analysts who raised their earnings per share estimates for the current fiscal year over the past 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_eps_14d_medium`

Count of unique analysts who raised their estimate for current fiscal year (FY1) earnings over the past 14 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_eps_14d_short_3`

Count of analysts who raised FY1 earnings estimates over the past 14 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_eps_30d_long`

Count of analysts who raised their estimates for current fiscal year (FY1) earnings over the last 30 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_eps_7d_long`

Count of unique analysts who raised their estimate for current fiscal year (FY1) earnings over the past 7 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_eps_7d_short`

Count of unique analysts who raised their estimate for current fiscal year (FY1) earnings over the past 7 calendar days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_revenue_14d_long`

Count of unique analysts who raised their estimate for current fiscal year (FY1) revenue over the past 14 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_revenue_14d_short_2`

Count of analysts who raised FY1 revenue estimates over the past 14 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_revenue_30d_long`

Count of analysts who raised their estimates for current fiscal year (FY1) revenue over the last 30 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_revenue_7d_long`

Count of analysts who raised FY1 revenue estimates over the past 7 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_revenue_7d_medium`

Count of unique analysts who raised their estimate for current fiscal year (FY1) revenue over the past 7 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_annual_revenue_7d_short`

Count of analysts who raised current fiscal year (FY1) revenue estimates for the stock over the past 7 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_ebitda_14d_medium`

Count of analysts who raised FQ2 EBITDA estimates over the past 14 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_ebitda_30d_long`

Count of analysts who raised their estimates for next fiscal quarter (FQ2) EBITDA over the last 30 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_ebitda_30d_medium`

Count of unique analysts who raised their estimate for next fiscal quarter (FQ2) EBITDA over the past 30 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_ebitda_7d_medium`

Count of unique analysts who raised their estimate for next fiscal quarter (FQ2) EBITDA over the past 7 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_eps_14d_long`

Count of unique analysts who raised their estimate for next fiscal quarter (FQ2) earnings over the past 14 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_eps_14d_short`

Count of analysts who raised next fiscal quarter (FQ2) earnings estimates over the past 14 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_eps_30d_medium`

Count of unique analysts who raised their estimate for next fiscal quarter (FQ2) earnings over the past 30 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_eps_7d_short`

Count of analysts who raised their estimates for next fiscal quarter (FQ2) earnings over the last 7 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_revenue_30d_long`

Count of analysts who raised FQ2 revenue estimates over the past 30 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_quarter_revenue_30d_short`

Count of analysts who raised FQ2 revenue estimates over the past 30 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_ebitda_14d_short`

Count of unique analysts who raised their estimate for next fiscal year (FY2) EBITDA over the past 14 calendar days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_ebitda_30d_medium`

Count of analysts who raised their estimates for next fiscal year (FY2) EBITDA over the last 30 days, medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_ebitda_30d_short`

Count of unique analysts who raised their estimate for next fiscal year (FY2) EBITDA over the past 30 calendar days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_ebitda_7d_long`

Count of analysts who raised their estimates for next fiscal year (FY2) EBITDA over the last 7 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_ebitda_7d_short`

Count of analysts who raised their estimates for next fiscal year (FY2) EBITDA over the last 7 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_eps_14d_medium`

Count of analysts who raised their estimates for next fiscal year (FY2) earnings over the last 14 days, medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_eps_30d_long`

Count of unique analysts who raised their estimate for next fiscal year (FY2) earnings over the past 30 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_eps_30d_medium`

Count of analysts who raised FY2 earnings estimates over the past 30 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_eps_7d_medium`

Count of analysts who raised next fiscal year (FY2) earnings estimates over the past 7 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_revenue_14d_long`

Number of analysts who raised their revenue estimates for the next fiscal year over the past 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_revenue_14d_medium`

Count of unique analysts who raised their estimate for next fiscal year (FY2) revenue over the past 14 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_revenue_7d_long`

Count of analysts who raised their estimates for next fiscal year (FY2) revenue over the last 7 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_next_year_revenue_7d_short`

Count of analysts who raised FY2 revenue estimates over the past 7 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_ebitda_14d_medium`

Count of analysts who raised FQ1 EBITDA estimates over the past 14 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_ebitda_30d_long`

Count of analysts who raised their estimates for current fiscal quarter (FQ1) EBITDA over the last 30 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_ebitda_30d_medium`

Count of analysts who raised FQ1 EBITDA estimates over the past 30 days; medium-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_ebitda_7d_medium`

Count of unique analysts who raised their estimate for current fiscal quarter (FQ1) EBITDA over the past 7 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_ebitda_7d_short`

Count of analysts who raised their estimates for current fiscal quarter (FQ1) EBITDA over the last 7 days, short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_eps_14d_short`

Count of analysts who increased their current fiscal quarter (FQ1) earnings estimates over the last 14 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_eps_30d_long`

Number of analysts who raised their earnings per share estimates for the current quarter over the past 30 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_eps_30d_medium`

Count of analysts who increased their current fiscal quarter (FQ1) earnings estimates over the last 30 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_eps_7d_long_2`

Count of analysts who raised FQ1 earnings estimates over the past 7 days; long-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_eps_7d_medium`

Count of unique analysts who raised their estimate for current fiscal quarter (FQ1) earnings over the past 7 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_revenue_14d_long`

Count of analysts who raised their estimates for current fiscal quarter (FQ1) revenue over the last 14 days, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_revenue_14d_medium`

Count of unique analysts who raised their estimate for current fiscal quarter (FQ1) revenue over the past 14 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_revenue_30d_long`

Count of unique analysts who raised their estimate for current fiscal quarter (FQ1) revenue over the past 30 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_increasing_quarterly_revenue_7d_long`

Count of unique analysts who raised their estimate for current fiscal quarter (FQ1) revenue over the past 7 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_ebitda_14d_medium_2`

Number of analysts who decreased their next quarter EBITDA estimates over the past 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_ebitda_14d_short_2`

Count of analysts who revised their EBITDA estimate for the next fiscal quarter (FQ2) downward over the past 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_ebitda_30d_long_2`

Count of analysts who revised their EBITDA estimate for the next fiscal quarter (FQ2) downward over the past 30 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_ebitda_30d_short_2`

Count of distinct analysts who lowered their estimate for next fiscal quarter (FQ2) EBITDA over the trailing 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_ebitda_7d_long_2`

Number of analysts who decreased their next quarter EBITDA estimates over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_ebitda_7d_medium_2`

Count of analysts who revised their EBITDA estimate for the next fiscal quarter (FQ2) downward over the past 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_revenue_14d_medium_2`

Count of analysts who revised their revenue estimate for the next fiscal quarter (FQ2) downward over the past 14 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_revenue_14d_short_2`

Count of distinct analysts who lowered their estimate for next fiscal quarter (FQ2) revenue over the trailing 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_revenue_7d_long_2`

Number of analysts who decreased their next quarter revenue estimates over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_quarter_revenue_7d_medium_2`

Count of distinct analysts who lowered their estimate for next fiscal quarter (FQ2) revenue over the trailing 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_ebitda_14d_long_2`

Number of analysts who decreased their next fiscal year EBITDA estimates over the past 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_ebitda_14d_medium_2`

Number of analysts who decreased their next fiscal year EBITDA estimates over the past 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_ebitda_14d_short_2`

Count of analysts who revised their EBITDA estimate for the current fiscal year (FY1) downward over the past 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_ebitda_30d_long`

Count of distinct analysts who lowered their estimate for current fiscal year (FY1) EBITDA over the trailing 30 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_ebitda_30d_medium_2`

Count of analysts who revised their EBITDA estimate for the current fiscal year (FY1) downward over the past 30 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_eps_30d_short_2`

Count of distinct analysts who lowered their estimate for current fiscal year (FY1) earnings over the trailing 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_eps_7d_medium`

Count of distinct analysts who lowered their estimate for current fiscal year (FY1) earnings over the trailing 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_eps_7d_short_2`

Count of distinct analysts who lowered their estimate for current fiscal year (FY1) earnings over the trailing 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_revenue_14d_medium_2`

Count of distinct analysts who lowered their estimate for current fiscal year (FY1) revenue over the trailing 14 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_next_year_revenue_30d_short_2`

Count of analysts who revised their revenue estimate for the current fiscal year (FY1) downward over the past 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_ebitda_14d_long`

Count of distinct analysts who lowered their estimate for current fiscal quarter (FQ1) EBITDA over the trailing 14 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_ebitda_7d_long_3`

Number of analysts who decreased their current quarter EBITDA estimates over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_ebitda_7d_short_2`

Count of analysts who revised their EBITDA estimate for the current fiscal quarter (FQ1) downward over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_eps_14d_long_3`

Number of analysts who decreased their current quarter earnings per share estimates over the past 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_eps_14d_medium_3`

Count of analysts who revised their earnings estimate for the current fiscal quarter (FQ1) downward over the past 14 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_eps_30d_short_3`

Count of distinct analysts who lowered their estimate for current fiscal quarter (FQ1) earnings over the trailing 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_revenue_14d_long_2`

Number of analysts who decreased their current quarter revenue estimates over the past 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_revenue_30d_short_2`

Count of analysts who revised their revenue estimate for the current fiscal quarter (FQ1) downward over the past 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_revenue_7d_long_2`

Number of analysts who decreased their current quarter revenue estimates over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_lowering_quarterly_revenue_7d_medium_2`

Number of analysts who decreased their current quarter revenue estimates over the past 7 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_prior_quarterly_eps_7d_long`

Number of analysts included in the mean estimate for current quarter earnings per share from 7 days prior, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9707 (97.07%)
- Value score: Not reported

### `analyst_count_prior_quarterly_eps_7d_medium`

Number of analysts included in the mean estimate for current quarter earnings per share from 7 days prior, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9707 (97.07%)
- Value score: Not reported

### `analyst_count_prior_quarterly_eps_7d_short`

Number of analysts included in the mean estimate for current quarter earnings per share from 7 days prior, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9707 (97.07%)
- Value score: Not reported

### `analyst_count_raising_fy2_ebitda_7d_medium_2`

Count of analysts who revised their EBITDA estimate for the next fiscal year (FY2) upward over the past 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_fy2_eps_7d_short_2`

Count of analysts who revised their earnings estimate for the next fiscal year (FY2) upward over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_fy2_revenue_30d_long_2`

Count of analysts who revised their revenue estimate for the next fiscal year (FY2) upward over the past 30 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_fy2_revenue_30d_short_2`

Count of distinct analysts who raised their estimate for next fiscal year (FY2) revenue over the trailing 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_ebitda_14d_short_2`

Count of distinct analysts who raised their estimate for next fiscal quarter (FQ2) EBITDA over the trailing 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_ebitda_7d_long_2`

Number of analysts who increased their next quarter EBITDA estimates over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_ebitda_7d_short_2`

Count of distinct analysts who raised their estimate for next fiscal quarter (FQ2) EBITDA over the trailing 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_eps_30d_short_2`

Number of analysts who increased their next quarter earnings per share estimates over the past 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_eps_7d_long_2`

Number of analysts who increased their next quarter earnings per share estimates over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_revenue_14d_long_2`

Number of analysts who increased their next quarter revenue estimates over the past 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_revenue_14d_medium_2`

Count of analysts who revised their revenue estimate for the next fiscal quarter (FQ2) upward over the past 14 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_revenue_30d_medium_2`

Count of analysts who revised their revenue estimate for the next fiscal quarter (FQ2) upward over the past 30 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_revenue_7d_medium_2`

Count of distinct analysts who raised their estimate for next fiscal quarter (FQ2) revenue over the trailing 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_quarter_revenue_7d_short_2`

Count of analysts who revised their revenue estimate for the next fiscal quarter (FQ2) upward over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_year_ebitda_30d_long_2`

Count of analysts who revised their EBITDA estimate for the current fiscal year (FY1) upward over the past 30 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_year_ebitda_7d_long_2`

Count of analysts who revised their EBITDA estimate for the current fiscal year (FY1) upward over the past 7 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_year_eps_7d_medium_2`

Count of distinct analysts who raised their estimate for current fiscal year (FY1) earnings over the trailing 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_year_revenue_14d_medium_2`

Count of analysts who revised their revenue estimate for the current fiscal year (FY1) upward over the past 14 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_year_revenue_30d_medium_2`

Count of distinct analysts who raised their estimate for current fiscal year (FY1) revenue over the trailing 30 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_next_year_revenue_30d_short_2`

Count of analysts who revised their revenue estimate for the current fiscal year (FY1) upward over the past 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_quarterly_ebitda_14d_short_2`

Count of distinct analysts who raised their estimate for current fiscal quarter (FQ1) EBITDA over the trailing 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_quarterly_ebitda_30d_short_2`

Count of analysts who revised their EBITDA estimate for the current fiscal quarter (FQ1) upward over the past 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_quarterly_ebitda_7d_long_2`

Count of analysts who revised their EBITDA estimate for the current fiscal quarter (FQ1) upward over the past 7 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_quarterly_eps_14d_long_2`

Count of analysts who revised their earnings estimate for the current fiscal quarter (FQ1) upward over the past 14 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_count_raising_quarterly_revenue_30d_short_2`

Count of analysts who revised their revenue estimate for the current fiscal quarter (FQ1) upward over the past 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_14d_long_2`

Count of analyst recommendation downgrades over the past 14 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_14d_medium`

Number of analyst recommendation downgrades over the past 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_14d_short`

Count of analyst recommendation downgrades over the past 14 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_30d_long_2`

Number of analyst recommendation downgrades over the past 30 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_30d_long_3`

Count of analyst recommendation downgrades in the past 30 days, long-horizon (approximately 90–150+ days) component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analyst_recommendation_downgrades_30d_medium_2`

Count of analyst recommendation downgrades over the past 30 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_30d_medium_3`

Count of analyst recommendation downgrades in the past 30 days, medium-horizon (approximately 20–60 days) component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analyst_recommendation_downgrades_30d_short_2`

Number of analyst recommendation downgrades over the past 30 calendar days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_30d_short_4`

Count of analyst recommendation downgrades in the past 30 days, short-horizon (approximately 4–14 days) component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analyst_recommendation_downgrades_60d_long_2`

Number of analyst recommendation downgrades over the past 60 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_60d_medium`

Number of analyst recommendation downgrades over the past 60 calendar days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_60d_short_2`

Count of analyst recommendation downgrades for the stock over the past 60 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_7d_long`

Number of analyst recommendation downgrades over the past 7 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_7d_medium_2`

Number of analyst recommendation downgrades over the past 7 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_7d_short`

Count of analyst recommendation downgrades over the past 7 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_90d_long_2`

Number of analyst recommendation downgrades over the past 90 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_90d_medium_2`

Number of analyst recommendation downgrades over the past 90 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_downgrades_90d_short`

Number of analyst recommendation downgrades over the past 90 days, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_mean_change_60d_long`

Average change in analyst recommendations over the past 60 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9935 (99.35%)
- Value score: Not reported

### `analyst_recommendation_upgrades_14d_long`

Number of analyst recommendation upgrades for the stock over the last 14 days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_14d_medium_2`

Count of analyst recommendation upgrades over the past 14 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_14d_short_2`

Number of analyst recommendation upgrades over the past 14 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_30d_long`

Count of analyst recommendation upgrades over the past 30 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_30d_long_2`

Count of analyst recommendation upgrades in the past 30 days, long-horizon (approximately 90–150+ days) component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analyst_recommendation_upgrades_30d_medium_2`

Count of analyst recommendation upgrades over the past 30 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_30d_medium_3`

Count of analyst recommendation upgrades in the past 30 days, medium-horizon (approximately 20–60 days) component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analyst_recommendation_upgrades_30d_short_3`

Number of analyst recommendation upgrades over the past 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_30d_short_4`

Count of analyst recommendation upgrades in the past 30 days, short-horizon (approximately 4–14 days) component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analyst_recommendation_upgrades_60d_long`

Number of analyst recommendation upgrades over the past 60 calendar days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_60d_medium_2`

Count of analyst recommendation upgrades over the past 60 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_60d_short`

Number of analyst recommendation upgrades over the past 60 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_7d_long_2`

Number of analyst recommendation upgrades over the past 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_7d_medium`

Number of analyst recommendation upgrades over the past 7 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_7d_short`

Number of analyst recommendation upgrades for the stock over the last 7 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_90d_long`

Count of analyst recommendation upgrades over the past 90 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_90d_medium`

Number of analyst recommendation upgrades over the past 90 days, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_recommendation_upgrades_90d_short_2`

Count of analyst recommendation upgrades for the stock over the past 90 days; short-horizon component of the DHD ARM signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_revision_percentile_score_long_2`

Percentile score reflecting the magnitude and direction of analyst estimate revisions (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_revision_percentile_score_long_3`

Percentile score reflecting the magnitude and direction of analyst estimate revisions (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `analyst_revision_percentile_score_medium_2`

Percentile score reflecting the magnitude and direction of analyst estimate revisions over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `analyst_revision_percentile_score_medium_21`

Percentile score reflecting the magnitude and direction of analyst estimate revisions (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_revision_percentile_score_short`

Percentile score reflecting the magnitude and direction of analyst estimate revisions, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_revision_percentile_score_short_2`

Percentile score reflecting the magnitude and direction of analyst estimate revisions (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `analyst_revision_score_5d_long`

Average analyst revision score over the last 5 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `analyst_revision_score_5d_medium`

Average analyst revision score over the last 5 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `analyst_revision_score_change_30d_long`

Change in analyst revision score over the past 30 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9887 (98.87%)
- Value score: Not reported

### `analyst_revision_score_change_30d_short`

Change in analyst revision score over the past 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9887 (98.87%)
- Value score: Not reported

### `analysts_lowering_fq1_ebitda_est_30d_long`

Count of analysts who decreased their current fiscal quarter (FQ1) EBITDA estimates over the last 30 days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq1_ebitda_est_30d_medium`

Count of analysts revising downward EBITDA estimates for the current fiscal quarter (FQ1) over the past 30 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq1_ebitda_est_7d_medium`

Count of analysts revising downward EBITDA estimates for the current fiscal quarter (FQ1) over the past 7 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq1_revenue_est_14d_medium`

Count of analysts who decreased their current fiscal quarter (FQ1) revenue estimates over the last 14 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq1_revenue_est_14d_short`

Count of analysts who decreased their current fiscal quarter (FQ1) revenue estimates over the last 14 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq1_revenue_est_30d_long`

Count of analysts revising downward revenue estimates for the current fiscal quarter (FQ1) over the past 30 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq2_ebitda_est_14d_long`

Count of analysts revising downward EBITDA estimates for the next fiscal quarter (FQ2) over the past 14 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq2_eps_est_14d_short`

Count of analysts revising downward earnings estimates for the next fiscal quarter (FQ2) over the past 14 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq2_eps_est_30d_medium`

Count of analysts who decreased their next fiscal quarter (FQ2) earnings estimates over the last 30 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fq2_revenue_est_30d_medium`

Count of analysts revising downward revenue estimates for the next fiscal quarter (FQ2) over the past 30 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fy1_ebitda_est_7d_medium`

Count of analysts revising downward EBITDA estimates for the current fiscal year (FY1) over the past 7 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fy1_ebitda_est_7d_short`

Count of analysts who decreased their current fiscal year (FY1) EBITDA estimates over the last 7 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fy1_revenue_est_14d_short`

Count of analysts who decreased their current fiscal year (FY1) revenue estimates over the last 14 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fy1_revenue_est_30d_long`

Count of analysts revising downward revenue estimates for the current fiscal year (FY1) over the past 30 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_fy1_revenue_est_7d_long`

Number of analysts who have decreased their next fiscal year revenue estimates in the past 7 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_lowering_quarterly_eps_est_30d_long`

Count of analysts who decreased their FQ1 earnings estimates in the past 30 days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analysts_lowering_quarterly_eps_est_30d_medium`

Number of analysts who lowered their FQ1 earnings estimates during the past 30 days, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analysts_lowering_quarterly_eps_est_30d_short`

Number of analysts who lowered their earnings estimates for the current fiscal quarter (FQ1) during the past 30 days, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analysts_lowering_quarterly_eps_est_7d_medium`

Count of analysts revising downward earnings estimates for the current fiscal quarter (FQ1) over the past 7 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq1_ebitda_est_14d_long`

Count of analysts revising upward EBITDA estimates for the current fiscal quarter (FQ1) over the past 14 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq1_revenue_est_14d_short`

Count of analysts revising upward revenue estimates for the current fiscal quarter (FQ1) over the past 14 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq1_revenue_est_30d_medium`

Count of analysts who increased their current fiscal quarter (FQ1) revenue estimates over the last 30 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq1_revenue_est_7d_medium`

Count of analysts revising upward revenue estimates for the current fiscal quarter (FQ1) over the past 7 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq1_revenue_est_7d_short`

Count of analysts revising upward revenue estimates for the current fiscal quarter (FQ1) over the past 7 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq2_ebitda_est_14d_long`

Count of analysts revising upward EBITDA estimates for the next fiscal quarter (FQ2) over the past 14 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq2_ebitda_est_30d_short`

Count of analysts who increased their next fiscal quarter (FQ2) EBITDA estimates over the last 30 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq2_eps_est_14d_medium`

Count of analysts revising upward earnings estimates for the next fiscal quarter (FQ2) over the past 14 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq2_eps_est_30d_long`

Count of analysts revising upward earnings estimates for the next fiscal quarter (FQ2) over the past 30 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq2_eps_est_7d_medium`

Count of analysts revising upward earnings estimates for the next fiscal quarter (FQ2) over the past 7 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq2_revenue_est_14d_short`

Count of analysts revising upward revenue estimates for the next fiscal quarter (FQ2) over the past 14 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fq2_revenue_est_7d_long`

Count of analysts revising upward revenue estimates for the next fiscal quarter (FQ2) over the past 7 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy1_ebitda_est_14d_short`

Count of analysts who increased their current fiscal year (FY1) EBITDA estimates over the last 14 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy1_ebitda_est_30d_medium`

Count of analysts revising upward EBITDA estimates for the current fiscal year (FY1) over the past 30 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy1_eps_est_30d_medium`

Count of analysts who increased their current fiscal year (FY1) earnings estimates over the last 30 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy1_eps_est_30d_short`

Count of analysts revising upward earnings estimates for the current fiscal year (FY1) over the past 30 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_ebitda_est_14d_long`

Count of analysts who increased their next fiscal year (FY2) EBITDA estimates over the last 14 days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_ebitda_est_14d_medium`

Count of analysts revising upward EBITDA estimates for the next fiscal year (FY2) over the past 14 days (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_ebitda_est_30d_long`

Count of analysts who increased their next fiscal year (FY2) EBITDA estimates over the last 30 days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_eps_est_14d_long`

Count of analysts who increased their next fiscal year (FY2) earnings estimates over the last 14 days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_eps_est_14d_short`

Count of analysts who increased their next fiscal year (FY2) earnings estimates over the last 14 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_eps_est_30d_short`

Count of analysts who increased their next fiscal year (FY2) earnings estimates over the last 30 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_eps_est_7d_long`

Count of analysts who revised upward their earnings estimates for the next fiscal year (FY2) over the past 7 days (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_revenue_est_14d_short`

Count of analysts revising upward revenue estimates for the next fiscal year (FY2) over the past 14 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_revenue_est_30d_medium`

Count of analysts who increased their next fiscal year (FY2) revenue estimates over the last 30 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_fy2_revenue_est_7d_medium`

Count of analysts who increased their next fiscal year (FY2) revenue estimates over the last 7 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_quarterly_eps_est_14d_medium`

Count of analysts who increased their current fiscal quarter (FQ1) earnings estimates over the last 14 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_quarterly_eps_est_30d_long`

Count of analysts who increased their FQ1 earnings estimates in the past 30 days; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analysts_raising_quarterly_eps_est_30d_medium`

Number of analysts who revised upward their FQ1 earnings estimates during the past 30 days

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analysts_raising_quarterly_eps_est_30d_short`

Number of analysts who revised upward their FQ1 earnings estimates during the past 30 days

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `analysts_raising_quarterly_eps_est_30d_short_2`

Count of analysts who revised upward their earnings estimates for the current fiscal quarter (FQ1) over the past 30 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analysts_raising_quarterly_eps_est_7d_short`

Count of analysts who increased their current fiscal quarter (FQ1) earnings estimates over the last 7 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_14d_long`

Average percentage change in analyst estimates for forward 12-month EBITDA over 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8575 (85.75%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_14d_medium`

Average percentage change in analyst estimates for forward 12-month EBITDA over 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8575 (85.75%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_14d_short`

Average percentage change in analyst estimates for forward 12-month EBITDA over 14 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8575 (85.75%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_30d_long_2`

Mean percentage change in the forward 12-month EBITDA consensus estimate over the past 30 days, long-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8534 (85.34%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_30d_medium_3`

Mean percentage change in the forward 12-month EBITDA consensus estimate over the past 30 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8534 (85.34%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_30d_short_3`

Average percentage change in forward 12-month EBITDA analyst estimates over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8534 (85.34%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_60d_long_2`

Average percentage change in analyst estimates for forward 12-month EBITDA over 60 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8452 (84.52%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_60d_medium`

Average percentage change in analyst estimates for forward 12-month EBITDA over 60 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8452 (84.52%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_60d_short_3`

Mean percentage change in analysts’ forward 12-month (F12M) EBITDA estimates over the past 60 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8452 (84.52%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_7d_long_4`

Mean percentage change in the forward 12-month EBITDA consensus estimate over the past 7 days, long-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.859 (85.90%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_7d_medium_2`

Average percentage change in analyst estimates for forward 12-month EBITDA over 7 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.859 (85.90%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_7d_short`

Average percentage change in analyst estimates for forward 12-month EBITDA over 7 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.859 (85.90%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_90d_long_3`

Average percentage change in forward 12-month EBITDA analyst estimates over 90 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8372 (83.72%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_90d_medium_2`

Average percentage change in analyst estimates for forward 12-month EBITDA over 90 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8372 (83.72%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_ebitda_90d_short`

Average percentage change in analyst estimates for forward 12-month EBITDA over 90 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8372 (83.72%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_14d_long_3`

Average percentage change in analyst estimates for forward 12-month earnings over 14 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_14d_medium_2`

Average percentage change in analyst estimates for forward 12-month earnings over 14 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_14d_short`

Average percentage change in analyst estimates for forward 12-month earnings per share over 14 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_30d_long_2`

Average percentage change in analyst estimates for forward 12-month earnings over 30 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9957 (99.57%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_30d_medium_2`

Average percentage change in analyst estimates for forward 12-month earnings over 30 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9957 (99.57%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_30d_short_3`

Mean percentage change in analysts’ forward 12-month (F12M) earnings (EPS) estimates over the past 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9957 (99.57%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_60d_long_3`

Average percentage change in forward 12-month earnings analyst estimates over 60 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_60d_medium_3`

Average percentage change in forward 12-month earnings analyst estimates over 60 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_60d_short`

Average percentage change in analyst estimates for forward 12-month earnings per share over 60 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_7d_long`

Average percentage change in analyst estimates for forward 12-month earnings per share over 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9998 (99.98%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_7d_medium_2`

Average percentage change in analyst estimates for forward 12-month earnings over 7 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9998 (99.98%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_7d_short_2`

Average percentage change in analyst estimates for forward 12-month earnings over 7 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9998 (99.98%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_90d_long_2`

Average percentage change in analyst estimates for forward 12-month earnings over 90 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.983 (98.30%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_90d_medium_3`

Mean percentage change in analysts’ forward 12-month (F12M) earnings (EPS) estimates over the past 90 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.983 (98.30%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_eps_90d_short_2`

Average percentage change in analyst estimates for forward 12-month earnings over 90 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.983 (98.30%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_14d_long_3`

Average percentage change in analyst estimates for forward 12-month revenue over 14 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9935 (99.35%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_14d_medium_2`

Average percentage change in analyst estimates for forward 12-month revenue over 14 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9935 (99.35%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_14d_short_3`

Mean percentage change in analysts’ forward 12-month (F12M) revenue estimates over the past 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9935 (99.35%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_30d_long_2`

Average percentage change in analyst estimates for forward 12-month revenue over 30 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9903 (99.03%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_30d_medium`

Average percentage change in analyst estimates for forward 12-month revenue over 30 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9903 (99.03%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_30d_short_2`

Average percentage change in analyst estimates for forward 12-month revenue over 30 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9903 (99.03%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_60d_long`

Average percentage change in analyst estimates for forward 12-month revenue over 60 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9838 (98.38%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_60d_medium`

Average percentage change in analyst estimates for forward 12-month revenue over 60 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9838 (98.38%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_60d_short_2`

Average percentage change in analyst estimates for forward 12-month revenue over 60 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9838 (98.38%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_7d_long_2`

Average percentage change in analyst estimates for forward 12-month revenue over 7 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9945 (99.45%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_7d_medium_3`

Mean percentage change in analysts’ forward 12-month (F12M) revenue estimates over the past 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9945 (99.45%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_7d_short_2`

Average percentage change in analyst estimates for forward 12-month revenue over 7 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9945 (99.45%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_90d_long_2`

Average percentage change in analyst estimates for forward 12-month revenue over 90 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9773 (97.73%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_90d_medium_3`

Average percentage change in forward 12-month revenue analyst estimates over 90 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9773 (97.73%)
- Value score: Not reported

### `avg_estimate_change_pct_f12m_revenue_90d_short_3`

Mean percentage change in analysts’ forward 12-month (F12M) revenue estimates over the past 90 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9773 (97.73%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_14d_long_3`

Average percentage change in analyst estimates for next quarter EBITDA over 14 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7907 (79.07%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_14d_medium`

Average percentage change in analyst estimates for next quarter EBITDA over 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7907 (79.07%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_14d_short_3`

Mean percentage change in the FQ2 EBITDA consensus estimate over the past 14 days, short-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7907 (79.07%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_30d_long_3`

Average percentage change in next quarter EBITDA analyst estimates over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7837 (78.37%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_30d_medium_2`

Mean percentage change in the next fiscal quarter (FQ2) EBITDA consensus estimate over the past 30 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7837 (78.37%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_30d_short_3`

Average percentage change in next quarter EBITDA analyst estimates over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7837 (78.37%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_60d_long`

Average percentage change in analyst estimates for next quarter EBITDA over 60 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7702 (77.02%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_60d_medium`

Average percentage change in analyst estimates for next quarter EBITDA over 60 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7702 (77.02%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_60d_short_3`

Average percentage change in next quarter EBITDA analyst estimates over 60 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7702 (77.02%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_7d_long_2`

Average percentage change in analyst estimates for next quarter EBITDA over 7 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7934 (79.34%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_7d_medium_2`

Mean percentage change in the FQ2 EBITDA consensus estimate over the past 7 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7934 (79.34%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_7d_short`

Average percentage change in analyst estimates for next quarter EBITDA over 7 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7934 (79.34%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_90d_long_2`

Average percentage change in analyst estimates for next quarter EBITDA over 90 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7569 (75.69%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_90d_medium`

Average percentage change in analyst estimates for next quarter EBITDA over 90 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7569 (75.69%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_ebitda_90d_short_2`

Average percentage change in analyst estimates for next quarter EBITDA over 90 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7569 (75.69%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_14d_long_2`

Average percentage change in analyst estimates for next quarter earnings over 14 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.973 (97.30%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_14d_medium`

Average percentage change in analyst estimates for next quarter earnings per share over 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.973 (97.30%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_14d_short`

Average percentage change in analyst estimates for next quarter earnings per share over 14 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.973 (97.30%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_30d_long_2`

Average percentage change in analyst estimates for next quarter earnings over 30 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9692 (96.92%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_30d_medium_2`

Average percentage change in analyst estimates for next quarter earnings over 30 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9692 (96.92%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_30d_short_2`

Average percentage change in analyst estimates for next quarter earnings over 30 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9692 (96.92%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_60d_long_2`

Average percentage change in analyst estimates for next quarter earnings over 60 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9617 (96.17%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_60d_medium_3`

Mean percentage change in the FQ2 earnings consensus estimate over the past 60 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9617 (96.17%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_60d_short_2`

Average percentage change in analyst estimates for next quarter earnings over 60 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9617 (96.17%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_7d_long_2`

Average percentage change in analyst estimates for next quarter earnings over 7 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_7d_medium`

Mean percentage change in analysts’ earnings estimates for the next fiscal quarter (FQ2) over the past 7 days, medium-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_7d_short`

Average percentage change in analyst estimates for next quarter earnings per share over 7 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_90d_long_3`

Average percentage change in next quarter earnings analyst estimates over 90 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9543 (95.43%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_90d_medium_3`

Average percentage change in next quarter earnings analyst estimates over 90 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9543 (95.43%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_eps_90d_short`

Average percentage change in analyst estimates for next quarter earnings per share over 90 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9543 (95.43%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_14d_long_2`

Average percentage change in analyst estimates for next quarter revenue over 14 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_14d_medium`

Average percentage change in analyst estimates for next quarter revenue over 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_14d_short_2`

Average percentage change in analyst estimates for next quarter revenue over 14 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_30d_long`

Average percentage change in analyst estimates for next quarter revenue over 30 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9568 (95.68%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_30d_medium_3`

Mean percentage change in the FQ2 revenue consensus estimate over the past 30 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9568 (95.68%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_30d_short`

Average percentage change in analyst estimates for next quarter revenue over 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9568 (95.68%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_60d_long_2`

Average percentage change in analyst estimates for next quarter revenue over 60 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9481 (94.81%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_60d_medium_3`

Mean percentage change in the FQ2 revenue consensus estimate over the past 60 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9481 (94.81%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_60d_short`

Average percentage change in analyst estimates for next quarter revenue over 60 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9481 (94.81%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_7d_long_3`

Mean percentage change in analysts’ revenue estimates for next fiscal quarter (FQ2) over the past 7 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.963 (96.30%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_7d_medium`

Average percentage change in analyst estimates for next quarter revenue over 7 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.963 (96.30%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_7d_short_3`

Mean percentage change in analysts’ revenue estimates for next fiscal quarter (FQ2) over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.963 (96.30%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_90d_long`

Average percentage change in analyst estimates for next quarter revenue over 90 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9394 (93.94%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_90d_medium`

Average percentage change in analyst estimates for next quarter revenue over 90 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9394 (93.94%)
- Value score: Not reported

### `avg_estimate_change_pct_next_quarter_revenue_90d_short_3`

Average percentage change in next quarter revenue analyst estimates over 90 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9394 (93.94%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_14d_long`

Average percentage change in analyst estimates for next fiscal year EBITDA over 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8612 (86.12%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_14d_medium`

Average percentage change in analyst estimates for next fiscal year EBITDA over 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8612 (86.12%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_14d_short_3`

Mean percentage change in analysts’ FY1 EBITDA estimates over the past 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8612 (86.12%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_30d_long_3`

Mean percentage change in analysts’ FY1 EBITDA estimates over the past 30 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8574 (85.74%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_30d_medium_3`

Mean percentage change in the consensus analyst estimate for current fiscal year (FY1) EBITDA over the past 30 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.8574 (85.74%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_30d_short`

Average percentage change in analyst estimates for next fiscal year EBITDA over 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8574 (85.74%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_60d_long`

Average percentage change in analyst estimates for next fiscal year EBITDA over 60 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8505 (85.05%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_60d_medium`

Average percentage change in analyst estimates for next fiscal year EBITDA over 60 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8505 (85.05%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_60d_short`

Average percentage change in analyst estimates for next fiscal year EBITDA over 60 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8505 (85.05%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_7d_long_2`

Average percentage change in analyst estimates for current fiscal year EBITDA over 7 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8625 (86.25%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_7d_medium_3`

Mean percentage change in the consensus analyst estimate for current fiscal year (FY1) EBITDA over the past 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8625 (86.25%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_7d_short`

Average percentage change in analyst estimates for next fiscal year EBITDA over 7 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8625 (86.25%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_90d_long_2`

Average percentage change in analyst estimates for current fiscal year EBITDA over 90 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8442 (84.42%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_90d_medium`

Average percentage change in analyst estimates for next fiscal year EBITDA over 90 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8442 (84.42%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_ebitda_90d_short_2`

Average percentage change in analyst estimates for current fiscal year EBITDA over 90 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8442 (84.42%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_14d_long_3`

Average percentage change in next fiscal year earnings analyst estimates over 14 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_14d_medium_2`

Mean percentage change in current fiscal year (FY1) earnings estimates over the past 14 days, medium-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_14d_short_2`

Average percentage change in analyst estimates for next fiscal year earnings per share over 14 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_30d_long_2`

Average percentage change in analyst estimates for current fiscal year earnings over 30 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_30d_medium_2`

Percentage change over the past 30 days in the consensus mean estimate of current fiscal year (FY1) earnings, medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 4
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_30d_short`

Average percentage change in analyst estimates for next fiscal year earnings per share over 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_60d_long`

Average percentage change in analyst estimates for next fiscal year earnings per share over 60 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9932 (99.32%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_60d_medium`

Average percentage change in analyst estimates for next fiscal year earnings per share over 60 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9932 (99.32%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_60d_short_2`

Average percentage change in analyst estimates for current fiscal year earnings over 60 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9932 (99.32%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_7d_long`

Average percentage change in analyst estimates for next fiscal year earnings per share over 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_7d_medium_3`

Mean percentage change in analysts’ earnings (EPS) estimates for the current fiscal year (FY1) over the past 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_7d_short_3`

Mean percentage change in analysts’ earnings (EPS) estimates for the current fiscal year (FY1) over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_90d_long`

Average percentage change in analyst estimates for next fiscal year earnings per share over 90 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_90d_medium_2`

Average percentage change in analyst estimates for current fiscal year earnings over 90 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_eps_90d_short_3`

Average percentage change in next fiscal year earnings analyst estimates over 90 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_14d_long`

Average percentage change in analyst estimates for next fiscal year revenue over 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_14d_medium_3`

Average percentage change in next fiscal year revenue analyst estimates over 14 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_14d_short_3`

Mean percentage change in analysts’ revenue estimates for the current fiscal year (FY1) over the past 14 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_30d_long`

Average percentage change in analyst estimates for next fiscal year revenue over 30 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9933 (99.33%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_30d_medium_3`

Mean percentage change in the consensus analyst estimate for current fiscal year (FY1) revenue over the past 30 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9933 (99.33%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_30d_short`

Average percentage change in analyst estimates for next fiscal year revenue over 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9933 (99.33%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_60d_long_2`

Average percentage change in analyst estimates for current fiscal year revenue over 60 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_60d_medium_2`

Average percentage change in analyst estimates for current fiscal year revenue over 60 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_60d_short_2`

Average percentage change in analyst estimates for current fiscal year revenue over 60 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_7d_long_3`

Average percentage change in next fiscal year revenue analyst estimates over 7 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.997 (99.70%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_7d_medium_2`

Average percentage change in analyst estimates for current fiscal year revenue over 7 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.997 (99.70%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_7d_short_3`

Mean percentage change in the consensus analyst estimate for current fiscal year (FY1) revenue over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.997 (99.70%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_90d_long_2`

Mean percentage change in the current fiscal year (FY1) revenue consensus estimate over the past 90 days, long-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9828 (98.28%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_90d_medium_3`

Average percentage change in next fiscal year revenue analyst estimates over 90 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9828 (98.28%)
- Value score: Not reported

### `avg_estimate_change_pct_next_year_revenue_90d_short_3`

Average percentage change in next fiscal year revenue analyst estimates over 90 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9828 (98.28%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_14d_long_2`

Average percentage change in analyst estimates for current quarter EBITDA over 14 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8026 (80.26%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_14d_medium_2`

Average percentage change in analyst estimates for current quarter EBITDA over 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8026 (80.26%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_14d_short_2`

Average percentage change in analyst estimates for current quarter EBITDA over 14 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8026 (80.26%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_30d_long`

Mean Percentage Change in Estimate for the current fiscal quarter EBITDA over 30 days, long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7974 (79.74%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_30d_medium`

Average percentage change in analyst estimates for current quarter EBITDA over 30 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7974 (79.74%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_30d_short_2`

Mean percentage change in the current fiscal quarter (FQ1) EBITDA consensus estimate over the past 30 days, short-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7974 (79.74%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_60d_long`

Average percentage change in analyst estimates for current quarter EBITDA over 60 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.788 (78.80%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_60d_medium`

Mean percentage change in analysts' estimate for EBITDA for the current fiscal quarter (FQ1), measured over the past 60 days — medium-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.788 (78.80%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_60d_short_2`

Mean percentage change in EBITDA estimates for the current fiscal quarter (FQ1) measured over the past 60 days (short-term horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.788 (78.80%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_7d_long_3`

Mean percentage change in analysts’ estimates for EBITDA for the current fiscal quarter over the past 7 days, long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8046 (80.46%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_7d_medium_3`

Mean percentage change in the consensus analyst estimate for current fiscal quarter (FQ1) EBITDA over the past 7 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8046 (80.46%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_7d_short_3`

Mean percentage change in analysts’ EBITDA estimates for the current fiscal quarter (FQ1) over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8046 (80.46%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_90d_long`

Mean Percentage Change in Estimate of EBITDA for the current fiscal quarter (FQ1) over 90 days, long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7792 (77.92%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_90d_medium`

Average percentage change in analyst estimates for current quarter EBITDA over 90 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7792 (77.92%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_ebitda_90d_short`

Mean percentage change in the estimate for EBITDA for the current fiscal quarter over the past 90 days (short-term horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7792 (77.92%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_14d_long_3`

Mean Percentage Change in Estimate for the current fiscal quarter (FQ1) earnings over 14 days, long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9773 (97.73%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_14d_medium`

Average percentage change in analyst estimates for current quarter earnings per share over 14 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9773 (97.73%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_14d_short_2`

Average percentage change in analyst estimates for current quarter earnings per share over 14 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9773 (97.73%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_30d_long_3`

Mean percentage change in analyst earnings estimates for the current fiscal quarter (FQ1) over the past 30 days; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.974 (97.40%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_30d_medium_2`

Mean percentage change in analysts' earnings estimate for the current fiscal quarter over 30 days (medium-term horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.974 (97.40%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_30d_short_3`

Mean percentage change in analysts’ earnings estimates for the current fiscal quarter (FQ1) over the past 30 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.974 (97.40%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_60d_long_2`

Mean percentage change in the earnings estimate for the current fiscal quarter (FQ1) over a 60-day window, long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9679 (96.79%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_60d_medium`

Mean percentage change in earnings estimates for Fiscal Quarter 1 (FQ1 — the current fiscal quarter) measured over 60 days, medium-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9679 (96.79%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_60d_short_2`

Mean percentage change in estimates for the current fiscal quarter (FQ1) earnings over a 60-day window, short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9679 (96.79%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_7d_long`

Mean percentage change in earnings estimates for the current fiscal quarter (FQ1) measured over 7 days (long-term horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9783 (97.83%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_7d_medium_3`

Mean percentage change in the FQ1 earnings consensus estimate over the past 7 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9783 (97.83%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_7d_short_3`

Mean percentage change in analysts’ earnings estimate for the current fiscal quarter (FQ1) over the past 7 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9783 (97.83%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_90d_long_3`

Mean Percentage Change in Estimate for the current fiscal quarter (FQ1) earnings over 90 days, long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9615 (96.15%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_90d_medium`

Mean percentage change in estimate for the current fiscal quarter (FQ1) earnings over 90 days (medium-term horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9615 (96.15%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_eps_90d_short_3`

Mean percentage change in analysts’ earnings estimates for the current fiscal quarter (FQ1) over the past 90 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9615 (96.15%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_14d_long_2`

Average percentage change in analyst estimates for current quarter revenue over 14 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9669 (96.69%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_14d_medium_3`

Mean percentage change in analysts’ revenue estimates for the current fiscal quarter (FQ1) over the past 14 days; medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9669 (96.69%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_14d_short_2`

Average percentage change in analyst estimates for current quarter revenue over 14 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9669 (96.69%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_30d_long_2`

Average percentage change in analyst estimates for current quarter revenue over 30 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9632 (96.32%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_30d_medium`

Average percentage change in analyst estimates for current quarter revenue over 30 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9632 (96.32%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_30d_short_2`

Average percentage change in analyst estimates for current quarter revenue over 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9632 (96.32%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_60d_long_3`

Mean percentage change in the FQ1 revenue consensus estimate over the past 60 days, long-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9565 (95.65%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_60d_medium_2`

Average percentage change in analyst estimates for current quarter revenue over 60 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9565 (95.65%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_60d_short_3`

Mean percentage change in the consensus analyst estimate for current fiscal quarter (FQ1) revenue over the past 60 days; short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9565 (95.65%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_7d_long_2`

Average percentage change in analyst estimates for current quarter revenue over 7 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9682 (96.82%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_7d_medium_2`

Mean percentage change in the FQ1 revenue consensus estimate over the past 7 days, medium-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9682 (96.82%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_7d_short_2`

Mean percentage change in current fiscal quarter (FQ1) revenue estimates over the past 7 days, short-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9682 (96.82%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_90d_long_3`

Mean percentage change in the FQ1 revenue consensus estimate over the past 90 days, long-term horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9497 (94.97%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_90d_medium`

Average percentage change in analyst estimates for current quarter revenue over 90 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9497 (94.97%)
- Value score: Not reported

### `avg_estimate_change_pct_quarterly_revenue_90d_short`

Average percentage change in analyst estimates for current quarter revenue over 90 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9497 (94.97%)
- Value score: Not reported

### `avg_recommendation_change_14d_long`

Average change in analyst recommendations over the past 14 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_recommendation_change_14d_medium_term_2`

Change in the average analyst recommendation over the past 14 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_recommendation_change_14d_short_3`

Change in the average analyst recommendation over the past 14 days; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_recommendation_change_30d_long`

Average change in analyst recommendations over the past 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `avg_recommendation_change_30d_medium`

Average change in analyst recommendations over the past 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `avg_recommendation_change_30d_short_3`

Average change in analyst recommendations over the past 30 days, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `avg_recommendation_change_60d_medium`

Average change in analyst recommendations over the past 60 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9935 (99.35%)
- Value score: Not reported

### `avg_recommendation_change_60d_short`

Average change in analyst recommendations over the past 60 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9935 (99.35%)
- Value score: Not reported

### `avg_recommendation_change_7d_long_3`

Average change in analyst recommendations over the past 7 days, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_recommendation_change_7d_medium_3`

Average change in analyst recommendations over the past 7 days, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_recommendation_change_7d_short`

Average change in analyst recommendations over the past 7 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `avg_recommendation_change_90d_long`

Average change in analyst recommendations over the past 90 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `avg_recommendation_change_90d_medium`

Change in the average analyst recommendation over the past 90 days; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `avg_recommendation_change_90d_short_3`

Average change in analyst recommendations over the past 90 days, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `avg_revisioncluster_revision_quarterly_eps_medium_2`

Average revision magnitude within a revision cluster for current quarter earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9 (90.00%)
- Value score: Not reported

### `avg_revisioncluster_revision_quarterly_eps_short_2`

Average revision magnitude within a revision cluster for current quarter earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9 (90.00%)
- Value score: Not reported

### `blended_growth_industry_percentile_long_term`

Industry-relative percentile of blended growth, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8769 (87.69%)
- Value score: Not reported

### `blended_growth_industry_percentile_medium_term`

Percentile rank of blended growth rate within the industry over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8769 (87.69%)
- Value score: Not reported

### `blended_growth_industry_percentile_short_term_2`

Industry percentile rank of a blended growth measure (combining near- and long-term growth), short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8769 (87.69%)
- Value score: Not reported

### `blended_growth_rate_smartestimate_long_term_2`

Blended growth rate derived from SmartEstimate inputs, on a long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8778 (87.78%)
- Value score: Not reported

### `blended_growth_rate_smartestimate_medium_term`

Blended growth rate derived from SmartEstimate inputs, on a medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8778 (87.78%)
- Value score: Not reported

### `blended_growth_rate_smartestimate_short_term`

Blended growth rate derived from SmartEstimate inputs, on a short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8778 (87.78%)
- Value score: Not reported

### `blended_growth_sector_percentile_long_term`

Sector percentile of a blended growth metric on the long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8769 (87.69%)
- Value score: Not reported

### `blended_growth_sector_percentile_medium_term`

Sector percentile of a blended growth metric on the medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8769 (87.69%)
- Value score: Not reported

### `blended_growth_sector_percentile_short_term`

Percentile rank of blended growth rate within the sector over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8769 (87.69%)
- Value score: Not reported

### `bold_estimate_flag_quarterly_eps_long_2`

Flag indicating the presence of a bold analyst estimate for current quarter earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `bold_estimate_flag_quarterly_eps_medium_2`

Flag indicating the presence of a bold analyst estimate for current quarter earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `bold_estimate_flag_quarterly_eps_short_2`

Flag indicating the presence of a bold analyst estimate for current quarter earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_negative_bold_estimates_quarterly_eps_long`

Number of bold analyst estimates below consensus for current quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_negative_bold_estimates_quarterly_eps_medium`

Number of bold analyst estimates below consensus for current quarter's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_negative_bold_estimates_quarterly_eps_short_2`

Number of negative bold analyst estimates for current quarter earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_positive_bold_estimates_quarterly_eps_long_2`

Number of positive bold analyst estimates for current quarter earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_positive_bold_estimates_quarterly_eps_medium`

Number of bold analyst estimates above consensus for current quarter's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_positive_bold_estimates_quarterly_eps_short_2`

Number of positive bold analyst estimates for current quarter earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_revisioncluster_analysts_quarterly_eps_long`

Number of analysts in a revision cluster for current quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `count_revisioncluster_analysts_quarterly_eps_medium_2`

Number of analysts participating in a revision cluster for current quarter earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `count_revisioncluster_analysts_quarterly_eps_short`

Number of analysts in a revision cluster for current quarter's earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `count_smartestimate_analysts_quarterly_eps_long`

Number of analysts included in SmartEstimate for current quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_smartestimate_analysts_quarterly_eps_medium_2`

Number of analysts included in SmartEstimate for current quarter earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `count_smartestimate_analysts_quarterly_eps_short`

Number of analysts included in SmartEstimate for current quarter's earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `country_percentile_rank_long_term`

Percentile rank of a stock within its country over a long time frame.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `country_percentile_rank_long_term_2`

Percentile rank of the stock within its country based on the model score (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `country_percentile_rank_long_term_3`

Percentile rank of a stock within its country, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `country_percentile_rank_medium_term_2`

Percentile rank of the stock within its country based on the model score (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `country_percentile_rank_medium_term_3`

Percentile rank of a stock within its country based on the model score, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `country_percentile_rank_short_term`

Percentile rank of a stock within its country over a short time frame.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `country_percentile_rank_short_term_2`

Float value of a stock's percentile rank within its country, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `country_percentile_rank_short_term_3`

Percentile rank of a stock within its country, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `current_year_growth_industry_percentile_earnings_long`

Industry percentile rank of this year’s EPS growth, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7691 (76.91%)
- Value score: Not reported

### `current_year_growth_industry_percentile_earnings_medium`

Percentile rank of current year earnings growth within the industry over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7691 (76.91%)
- Value score: Not reported

### `current_year_growth_industry_percentile_earnings_short`

Percentile rank of current year earnings growth within the industry over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7691 (76.91%)
- Value score: Not reported

### `current_year_growth_sector_percentile_earnings_long`

Sector percentile of earnings growth for this year, oriented to a long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7691 (76.91%)
- Value score: Not reported

### `current_year_growth_sector_percentile_earnings_medium`

Growth This Year Sector Percentile based on earnings on medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7691 (76.91%)
- Value score: Not reported

### `current_year_growth_sector_percentile_earnings_short_2`

Percentile rank of current year earnings growth within sector, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7691 (76.91%)
- Value score: Not reported

### `divisor_quarterly_eps_long`

Scaling factor used for current quarter's earnings calculations, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9712 (97.12%)
- Value score: Not reported

### `divisor_quarterly_eps_medium_2`

Scaling factor used for current quarter earnings calculations, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9712 (97.12%)
- Value score: Not reported

### `divisor_quarterly_eps_short_2`

Scaling factor used for current quarter earnings calculations, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9712 (97.12%)
- Value score: Not reported

### `earnings_to_price_industry_percentile_fy1_long_term`

Percentile rank of earnings-to-price ratio for the current fiscal year within the industry, over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `earnings_to_price_industry_percentile_fy1_medium_term_2`

Percentile ranking of earnings-to-price yield within industry for current fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `earnings_to_price_industry_percentile_fy1_short_term`

Industry percentile rank of earnings‑to‑price yield (E/P) based on FY1 earnings, short‑horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `earnings_to_price_sector_percentile_fy1_long_term`

Percentile rank within the sector of forward earnings yield (E/P) based on FY1 estimates, on a long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `earnings_to_price_sector_percentile_fy1_medium_term`

Percentile rank of earnings-to-price ratio for the current fiscal year within the sector, over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `earnings_to_price_sector_percentile_fy1_short_term`

Sector percentile rank of earnings‑to‑price yield (E/P) based on FY1 earnings, short‑horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `earnings_to_price_yield_smartestimate_fy1_long`

Earnings-to-price yield (E/P) computed using the SmartEstimate for the current fiscal year (FY1), evaluated on a long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_to_price_yield_smartestimate_fy1_medium`

Earnings-to-price yield (E/P) computed using the SmartEstimate for the current fiscal year (FY1), evaluated on a medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_to_price_yield_smartestimate_fy1_short`

Earnings-to-price yield (E/P) computed using the SmartEstimate for the current fiscal year (FY1), evaluated on a short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_to_price_yield_smartestimate_fy1_short_2`

Earnings yield using weighted analyst estimate for current fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.991 (99.10%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_f12m_long`

Earnings-to-price yield percentage using analyst-weighted earnings for the forward 12 months, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9949 (99.49%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_f12m_medium_2`

Earnings-to-price yield percentage using the weighted analyst estimate for the forward 12 months, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9949 (99.49%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_f12m_short_2`

Earnings-to-price yield percentage using the weighted analyst estimate for the forward 12 months, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9949 (99.49%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_fy1_long`

Earnings-to-price yield (inverse of P/E), expressed as a percentage, using the SmartEstimate for current fiscal year (FY1) EPS; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_fy1_medium_2`

Earnings-to-price yield percentage using the weighted analyst estimate for the current fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_fy1_short_2`

Earnings-to-price yield percentage using the weighted analyst estimate for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_fy2_long_2`

Earnings-to-price yield percentage using the weighted analyst estimate for the next fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9919 (99.19%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_fy2_medium`

Earnings-to-price yield (E/P), expressed as a percentage, calculated using SmartEstimate for next fiscal year (FY2) earnings; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9919 (99.19%)
- Value score: Not reported

### `earnings_to_price_yield_weighted_fy2_short_2`

Earnings-to-price yield percentage using the weighted analyst estimate for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9919 (99.19%)
- Value score: Not reported

### `earnings_yield_industry_percentile_fy1_long_term`

Industry percentile rank of earnings yield based on FY1 earnings, on a long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_yield_industry_percentile_fy1_medium_term`

Industry yield percentile for earnings in the current fiscal year, oriented to a medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_yield_industry_percentile_fy1_short_term`

Industry percentile rank of earnings yield based on FY1 earnings, on a short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_yield_sector_percentile_fy1_long_term_2`

Sector percentile rank of the company’s earnings yield (E/P) based on current fiscal year (FY1) earnings, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_yield_sector_percentile_fy1_medium_term`

Percentile rank within the sector of earnings yield based on current fiscal year (FY1) earnings, on the medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_yield_sector_percentile_fy1_short_term`

Sector percentile rank of earnings yield (E/P) based on FY1 earnings, short‑horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9893 (98.93%)
- Value score: Not reported

### `earnings_yield_smartestimate_fy1_long_term`

Earnings yield based on FY1 SmartEstimate on the long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.991 (99.10%)
- Value score: Not reported

### `earnings_yield_smartestimate_fy1_medium_term`

Earnings yield using SmartEstimate for the current fiscal year, over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.991 (99.10%)
- Value score: Not reported

### `estimate_diffusion_quarterly_eps_30d_long`

Normalized difference between the number of analysts raising and lowering current quarter earnings per share estimates over the past 30 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9315 (93.15%)
- Value score: Not reported

### `estimate_diffusion_quarterly_eps_30d_medium`

Normalized difference between the number of analysts raising and lowering current quarter earnings per share estimates over the past 30 days, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9315 (93.15%)
- Value score: Not reported

### `estimate_diffusion_quarterly_eps_30d_short`

Normalized difference between the number of analysts raising and lowering current quarter earnings per share estimates over the past 30 days, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9315 (93.15%)
- Value score: Not reported

### `expected_deviation_current_year_earnings_long`

Anticipated difference between weighted and consensus earnings for the current fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `expected_deviation_current_year_earnings_medium`

Predicted earnings surprise for the current fiscal year (FY1), measured as SmartEstimate minus consensus mean; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `expected_deviation_current_year_earnings_short`

Anticipated difference between weighted and consensus earnings for the current fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `expected_deviation_current_year_ebitda_long`

Anticipated difference between weighted and consensus EBITDA for the current fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `expected_deviation_current_year_ebitda_short_2`

Predicted difference between weighted and consensus EBITDA estimates for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `expected_deviation_current_year_revenue_medium_2`

Predicted difference between weighted and consensus revenue estimates for the current fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `expected_deviation_f12m_earnings_medium_2`

Predicted difference between weighted and consensus earnings estimates for the forward 12 months, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `expected_deviation_f12m_earnings_short`

Anticipated difference between weighted and consensus earnings for the forward 12 months, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `expected_deviation_f12m_ebitda_long_term_2`

Predicted difference between weighted and consensus EBITDA estimates for the forward 12 months, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `expected_deviation_f12m_ebitda_medium`

Anticipated difference between weighted and consensus EBITDA for the forward 12 months, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `expected_deviation_f12m_ebitda_short_term_2`

Predicted difference between weighted and consensus EBITDA estimates for the forward 12 months, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `expected_deviation_f12m_revenue_long_2`

Predicted difference between weighted and consensus revenue estimates for the forward 12 months, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `expected_deviation_f12m_revenue_medium`

Anticipated difference between weighted and consensus revenue for the forward 12 months, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `expected_deviation_next_quarter2_earnings_medium`

Anticipated difference between weighted and consensus earnings for the second upcoming fiscal quarter, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `expected_deviation_next_quarter2_earnings_short`

Anticipated difference between weighted and consensus earnings for the second upcoming fiscal quarter, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `expected_deviation_next_quarter2_ebitda_medium_2`

Predicted difference between weighted and consensus EBITDA estimates for the second next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `expected_deviation_next_quarter2_ebitda_short_2`

Predicted difference between weighted and consensus EBITDA estimates for the second next fiscal quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `expected_deviation_next_quarter2_revenue_long`

Anticipated difference between weighted and consensus revenue for the second upcoming fiscal quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `expected_deviation_next_quarter2_revenue_medium`

Anticipated difference between weighted and consensus revenue for the second upcoming fiscal quarter, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `expected_deviation_next_quarter2_revenue_short`

Predicted revenue surprise for the next fiscal quarter (FQ2), measured as SmartEstimate minus consensus mean; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `expected_deviation_next_quarter_revenue_long_2`

Predicted difference between weighted and consensus revenue estimates for the next fiscal quarter, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `expected_deviation_next_quarter_revenue_medium_2`

Predicted difference between weighted and consensus revenue estimates for the next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `expected_deviation_next_year2_earnings_long_term_2`

Predicted difference between weighted and consensus earnings estimates for the next fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `expected_deviation_next_year2_earnings_medium`

Anticipated difference between weighted and consensus earnings for the next fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `expected_deviation_next_year2_earnings_short`

Anticipated difference between weighted and consensus earnings for the next fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `expected_deviation_next_year2_ebitda_long_2`

Predicted difference between weighted and consensus EBITDA estimates for the next fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `expected_deviation_next_year2_ebitda_medium`

Anticipated difference between weighted and consensus EBITDA for the next fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `expected_deviation_next_year2_ebitda_short`

Anticipated difference between weighted and consensus EBITDA for the next fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `expected_deviation_next_year2_revenue_long_2`

Predicted difference between weighted and consensus revenue estimates for the next fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `expected_deviation_next_year2_revenue_medium`

Anticipated difference between weighted and consensus revenue for the next fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `expected_deviation_next_year2_revenue_short_2`

Predicted difference between weighted and consensus revenue estimates for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `expected_deviation_quarterly_earnings_long`

Predicted earnings surprise for the current fiscal quarter (FQ1), measured as SmartEstimate minus consensus mean; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `expected_deviation_quarterly_ebitda_long`

Predicted EBITDA surprise for the current fiscal quarter (FQ1), measured as SmartEstimate minus consensus mean; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `expected_deviation_quarterly_ebitda_short`

Anticipated difference between weighted and consensus EBITDA for the next fiscal quarter, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `expected_deviation_quarterly_revenue_short`

Anticipated difference between weighted and consensus revenue for the next fiscal quarter, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `expected_ebitda_surprise_year1_long`

Predicted percentage difference between forecasted and consensus EBITDA for the current fiscal year (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `expected_surprise_pct_current_year_earnings_long_2`

Percent difference between weighted and consensus earnings estimates for the current fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `expected_surprise_pct_current_year_earnings_short_2`

Percent difference between weighted and consensus earnings estimates for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `expected_surprise_pct_current_year_ebitda_medium_2`

Percent difference between weighted and consensus EBITDA estimates for the current fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `expected_surprise_pct_current_year_ebitda_short_2`

Percent difference between weighted and consensus EBITDA estimates for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `expected_surprise_pct_current_year_revenue_long_2`

Percent difference between weighted and consensus revenue estimates for the current fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `expected_surprise_pct_f12m_earnings_long_2`

Percent difference between weighted and consensus earnings estimates for the forward 12 months, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `expected_surprise_pct_f12m_earnings_medium`

Predicted percentage difference between weighted and consensus earnings for the forward 12 months, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `expected_surprise_pct_f12m_ebitda_long`

Predicted percentage difference between weighted and consensus EBITDA for the forward 12 months, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `expected_surprise_pct_f12m_ebitda_short`

Predicted percentage difference between weighted and consensus EBITDA for the forward 12 months, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `expected_surprise_pct_f12m_revenue_short_2`

Percent difference between weighted and consensus revenue estimates for the forward 12 months, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `expected_surprise_pct_fy1_earnings_medium`

Predicted percentage difference between weighted and consensus earnings for the current fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `expected_surprise_pct_fy1_revenue_medium`

Predicted percentage difference between weighted and consensus revenue for the current fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `expected_surprise_pct_fy1_revenue_short`

Predicted percentage difference between weighted and consensus revenue for the current fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter2_earnings_medium_2`

Percent difference between weighted and consensus earnings estimates for the second next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter2_earnings_short_2`

Percent difference between weighted and consensus earnings estimates for the second next fiscal quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter2_ebitda_medium_2`

Percent difference between weighted and consensus EBITDA estimates for the second next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter2_ebitda_short_2`

Percent difference between weighted and consensus EBITDA estimates for the second next fiscal quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter2_revenue_long_2`

Percent difference between weighted and consensus revenue estimates for the second next fiscal quarter, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter2_revenue_short`

Predicted percentage difference between weighted and consensus revenue for the second upcoming fiscal quarter, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter_earnings_medium_2`

Percent difference between weighted and consensus earnings estimates for the next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter_earnings_short_2`

Percent difference between weighted and consensus earnings estimates for the next fiscal quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `expected_surprise_pct_next_quarter_ebitda_short_2`

Percent difference between weighted and consensus EBITDA estimates for the next fiscal quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_earnings_long_2`

Percent difference between weighted and consensus earnings estimates for the next fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_earnings_short_2`

Percent difference between weighted and consensus earnings estimates for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_ebitda_long`

Predicted percentage difference between weighted and consensus EBITDA for the next fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_ebitda_medium_2`

Percent difference between weighted and consensus EBITDA estimates for the next fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_ebitda_short_2`

Percent difference between weighted and consensus EBITDA estimates for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_revenue_long`

Predicted percentage difference between weighted and consensus revenue for the next fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_revenue_medium_2`

Percent difference between weighted and consensus revenue estimates for the next fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `expected_surprise_pct_next_year2_revenue_short_2`

Percent difference between weighted and consensus revenue estimates for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `expected_surprise_pct_quarterly_earnings_long`

Predicted percentage difference between weighted and consensus earnings for the next fiscal quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `expected_surprise_pct_quarterly_revenue_long`

Predicted revenue surprise for the current fiscal quarter (FQ1), expressed as a percentage of the consensus mean; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `expected_surprise_pct_quarterly_revenue_medium`

Predicted revenue surprise for the current fiscal quarter (FQ1), expressed as a percentage of the consensus mean; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `five_day_average_model_score_short_term`

Average model score over the last 5 days for a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `five_day_avg_model_score_long_term`

Five-day average of the model score over a long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `five_day_avg_model_score_medium_term_2`

Five-day average of the model score over a medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `five_day_avg_model_score_short_term_2`

Five-day average of the model score over a short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `five_year_historical_growth_rate_long_term`

Historical growth rate over the past five years, measured over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7417 (74.17%)
- Value score: Not reported

### `five_year_historical_growth_rate_medium_term`

Historical growth rate over the past five years, measured over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7417 (74.17%)
- Value score: Not reported

### `five_year_historical_growth_rate_short_term`

Historical growth rate over the past five years, measured over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7417 (74.17%)
- Value score: Not reported

### `forecasted_revenue_surprise_12m_medium`

Predicted percentage difference between forecasted and consensus revenue for the next 12 months (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `forward_pe_mean_f12m_long`

Forward price-to-earnings ratio using mean analyst estimates for the next 12 months, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8275 (82.75%)
- Value score: Not reported

### `forward_pe_mean_f12m_medium`

Forward price-to-earnings ratio using mean analyst estimates for the next 12 months, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8275 (82.75%)
- Value score: Not reported

### `forward_pe_mean_f12m_short_2`

Forward price-to-earnings ratio using the mean analyst estimate for the forward 12 months, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8275 (82.75%)
- Value score: Not reported

### `forward_pe_mean_fy1_long_term`

Forward Price-to-Earnings ratio based on the consensus mean FY1 EPS estimate, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8024 (80.24%)
- Value score: Not reported

### `forward_pe_mean_fy1_medium_term_2`

Forward price-to-earnings ratio using mean analyst estimate for FY1, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8024 (80.24%)
- Value score: Not reported

### `forward_pe_mean_fy1_short_2`

Forward price-to-earnings ratio using the mean analyst estimate for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8057 (80.57%)
- Value score: Not reported

### `forward_pe_mean_fy1_short_term`

Forward price-to-earnings ratio using mean analyst estimate for the current fiscal year, over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8024 (80.24%)
- Value score: Not reported

### `forward_pe_mean_fy2_medium`

Forward P/E for next fiscal year using mean analyst EPS estimate, medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8413 (84.13%)
- Value score: Not reported

### `forward_pe_mean_fy2_short_2`

Forward price-to-earnings ratio using the mean analyst estimate for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8413 (84.13%)
- Value score: Not reported

### `forward_pe_smartestimate_fy1_long_term`

Forward price-to-earnings ratio based on SmartEstimate for the current fiscal year (FY1), on the long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8 (80.00%)
- Value score: Not reported

### `forward_pe_smartestimate_fy1_medium_term`

Forward Price-to-Earnings ratio based on SmartEstimate for FY1 EPS, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8 (80.00%)
- Value score: Not reported

### `forward_pe_smartestimate_fy1_medium_term_3`

Forward P/E using the SmartEstimate for current fiscal year (FY1) earnings per share; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8033 (80.33%)
- Value score: Not reported

### `forward_pe_smartestimate_fy1_short_term`

Forward price-to-earnings ratio using the FY1 SmartEstimate, on a short-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8 (80.00%)
- Value score: Not reported

### `forward_pe_weighted_f12m_medium`

Forward 12-month P/E using SmartEstimate EPS, medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8263 (82.63%)
- Value score: Not reported

### `forward_pe_weighted_fy1_long`

Forward P/E using the SmartEstimate for current fiscal year (FY1) earnings per share; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8033 (80.33%)
- Value score: Not reported

### `forward_pe_weighted_fy1_short_2`

Forward price-to-earnings ratio using the weighted analyst estimate for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8033 (80.33%)
- Value score: Not reported

### `forward_pe_weighted_fy2_long`

Forward price-to-earnings ratio using SmartEstimate for next fiscal year (FY2) earnings; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8397 (83.97%)
- Value score: Not reported

### `forward_pe_weighted_fy2_medium_2`

Forward price-to-earnings ratio using the weighted analyst estimate for the next fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8397 (83.97%)
- Value score: Not reported

### `forward_pe_weighted_fy2_short`

Forward P/E for next fiscal year using SmartEstimate EPS, short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8397 (83.97%)
- Value score: Not reported

### `global_percentile_rank_long_term_2`

Percentile rank of the stock globally based on the model score (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `global_percentile_rank_long_term_4`

Percentile rank of a stock globally based on the model score, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `global_percentile_rank_medium_term_2`

Percentile rank of the stock globally based on the model score (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `global_percentile_rank_medium_term_4`

Percentile rank of a stock globally based on the model score, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `global_percentile_rank_short_term`

Percentile rank of a stock globally based on the model score over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `global_percentile_rank_short_term_2`

Percentile rank of the stock globally based on the model score (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `global_percentile_rank_short_term_3`

Float value of a stock's percentile rank globally, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `growth_f12m_vs_t12m_earnings_smartestimate_long`

Growth of earnings from trailing 12 months to forward 12 months based on SmartEstimate, on a long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7794 (77.94%)
- Value score: Not reported

### `growth_f12m_vs_t12m_earnings_smartestimate_medium`

Growth from forward 12 months to trailing 12 months earnings based on SmartEstimate, on a medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7794 (77.94%)
- Value score: Not reported

### `growth_f12m_vs_t12m_earnings_smartestimate_short`

Growth from forward 12 months to trailing 12 months earnings based on SmartEstimate, on a short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7794 (77.94%)
- Value score: Not reported

### `growth_f24m_vs_f12m_earnings_smartestimate_long`

EPS growth from trailing 12 months to forward 24 months using SmartEstimate, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7505 (75.05%)
- Value score: Not reported

### `growth_f24m_vs_f12m_earnings_smartestimate_medium`

SmartEstimate-based earnings growth from forward 24 months vs trailing 12 months, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7505 (75.05%)
- Value score: Not reported

### `growth_f24m_vs_f12m_earnings_smartestimate_short`

EPS growth from trailing 12 months to forward 24 months using SmartEstimate, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7505 (75.05%)
- Value score: Not reported

### `growth_next_vs_this_year_earnings_smartestimate_long`

Expected EPS growth from this year (FY1) to next year (FY2) using SmartEstimate, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8065 (80.65%)
- Value score: Not reported

### `growth_next_vs_this_year_earnings_smartestimate_medium`

Growth of earnings from this fiscal year to next fiscal year based on SmartEstimate, on a medium-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8065 (80.65%)
- Value score: Not reported

### `growth_next_vs_this_year_earnings_smartestimate_medium_2`

Growth rate of SmartEstimate earnings from this year to next year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8121 (81.21%)
- Value score: Not reported

### `growth_next_vs_this_year_earnings_smartestimate_short_2`

Expected EPS growth from this year (FY1) to next year (FY2) using SmartEstimate, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8065 (80.65%)
- Value score: Not reported

### `growth_next_vs_this_year_earnings_weighted_long_3`

Growth rate of earnings from this year to next year using weighted analyst estimates, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8121 (81.21%)
- Value score: Not reported

### `growth_next_vs_this_year_earnings_weighted_short_2`

Growth rate of earnings from this year to next year using weighted analyst estimates, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8121 (81.21%)
- Value score: Not reported

### `growth_next_vs_this_year_ebitda_smartestimate_short`

Growth rate of SmartEstimate EBITDA from this year to next year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7453 (74.53%)
- Value score: Not reported

### `growth_next_vs_this_year_ebitda_weighted_long_2`

Growth rate of EBITDA from this year to next year using weighted analyst estimates, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7453 (74.53%)
- Value score: Not reported

### `growth_next_vs_this_year_ebitda_weighted_medium`

Growth rate of analyst-weighted EBITDA estimate from this year to next year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7453 (74.53%)
- Value score: Not reported

### `growth_next_vs_this_year_revenue_weighted_long_2`

Growth rate of revenue from this year to next year using weighted analyst estimates, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported

### `growth_next_vs_this_year_revenue_weighted_medium_2`

Growth rate of revenue from this year to next year using weighted analyst estimates, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported

### `growth_next_vs_this_year_revenue_weighted_short`

Growth rate of analyst-weighted revenue estimate from this year to next year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9683 (96.83%)
- Value score: Not reported

### `growth_this_vs_last_year_earnings_smartestimate_long`

EPS growth from last fiscal year to this fiscal year using SmartEstimate, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7692 (76.92%)
- Value score: Not reported

### `growth_this_vs_last_year_earnings_smartestimate_medium`

Growth rate of earnings from last fiscal year to this fiscal year based on SmartEstimate, on a medium-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7692 (76.92%)
- Value score: Not reported

### `growth_this_vs_last_year_earnings_smartestimate_short`

SmartEstimate growth rate from last year to this year earnings, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7692 (76.92%)
- Value score: Not reported

### `growth_this_vs_last_year_earnings_weighted_long`

SmartEstimate growth rate difference between this year’s earnings and last year’s earnings; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7742 (77.42%)
- Value score: Not reported

### `growth_this_vs_last_year_earnings_weighted_medium`

Growth rate of analyst-weighted earnings estimate from last year to this year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7742 (77.42%)
- Value score: Not reported

### `growth_this_vs_last_year_earnings_weighted_short`

Growth rate of analyst-weighted earnings estimate from last year to this year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7742 (77.42%)
- Value score: Not reported

### `growth_this_vs_last_year_ebitda_smartestimate_medium`

Growth rate of SmartEstimate EBITDA from last year to this year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6868 (68.68%)
- Value score: Not reported

### `growth_this_vs_last_year_ebitda_smartestimate_short`

Growth rate of SmartEstimate EBITDA from last year to this year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6868 (68.68%)
- Value score: Not reported

### `growth_this_vs_last_year_ebitda_weighted_long_2`

Growth rate of EBITDA from last year to this year using weighted analyst estimates, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6868 (68.68%)
- Value score: Not reported

### `growth_this_vs_last_year_revenue_weighted_long_2`

Growth rate of revenue from last year to this year using weighted analyst estimates, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9392 (93.92%)
- Value score: Not reported

### `growth_this_vs_last_year_revenue_weighted_medium`

Growth rate of analyst-weighted revenue estimate from last year to this year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9392 (93.92%)
- Value score: Not reported

### `growth_this_vs_last_year_revenue_weighted_short_3`

Growth rate of revenue from last year to this year using weighted analyst estimates, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9392 (93.92%)
- Value score: Not reported

### `highest_estimate_change_quarterly_eps_30d_long`

Percentage change in the highest analyst estimate for current quarter earnings per share over the past 30 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `highest_estimate_change_quarterly_eps_30d_medium`

Percentage change in the highest analyst estimate for current quarter earnings per share over the past 30 days, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `highest_estimate_change_quarterly_eps_30d_short`

Percentage change in the highest analyst estimate for current quarter earnings per share over the past 30 days, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `highest_estimate_prior_quarterly_eps_30d_long`

Highest analyst estimate for current quarter earnings per share from 30 days prior, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.967 (96.70%)
- Value score: Not reported

### `highest_estimate_prior_quarterly_eps_30d_medium`

Highest analyst estimate for current quarter earnings per share from 30 days prior, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.967 (96.70%)
- Value score: Not reported

### `highest_estimate_prior_quarterly_eps_30d_short`

Highest analyst estimate for current quarter earnings per share from 30 days prior, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.967 (96.70%)
- Value score: Not reported

### `last_fiscal_year_pe_long`

Price-to-earnings ratio based on last fiscal year's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7656 (76.56%)
- Value score: Not reported

### `last_fiscal_year_pe_long_term`

Price-to-earnings ratio based on last fiscal year's earnings, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7625 (76.25%)
- Value score: Not reported

### `last_fiscal_year_pe_medium`

Price-to-earnings ratio based on the last fiscal year's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7656 (76.56%)
- Value score: Not reported

### `last_fiscal_year_pe_medium_term_2`

Price-to-earnings ratio using last fiscal year’s actual earnings, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7625 (76.25%)
- Value score: Not reported

### `last_fiscal_year_pe_short`

Price-to-earnings ratio based on last fiscal year’s actual earnings; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7656 (76.56%)
- Value score: Not reported

### `last_fiscal_year_pe_short_term`

Price-to-earnings ratio based on last fiscal year’s actual earnings, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7625 (76.25%)
- Value score: Not reported

### `long_term_growth_industry_percentile_long_term`

Percentile rank within the industry for long-term growth, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8701 (87.01%)
- Value score: Not reported

### `long_term_growth_industry_percentile_medium_term_2`

Industry percentile of long-term growth estimates, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8701 (87.01%)
- Value score: Not reported

### `long_term_growth_industry_percentile_short_term`

Industry-relative percentile of long-term growth, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8701 (87.01%)
- Value score: Not reported

### `long_term_growth_sector_percentile_long_term`

Long Term Growth Percentile within Sector on long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8701 (87.01%)
- Value score: Not reported

### `long_term_growth_sector_percentile_medium_term`

Percentile rank within the sector of the company’s long-term growth estimate, evaluated on a medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8701 (87.01%)
- Value score: Not reported

### `long_term_growth_sector_percentile_short_term`

Long-term growth percentile within the company’s sector on the short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8701 (87.01%)
- Value score: Not reported

### `lowest_estimate_change_quarterly_eps_30d_long`

Percentage change in the lowest analyst estimate for current quarter earnings per share over the past 30 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `lowest_estimate_change_quarterly_eps_30d_medium`

Percentage change in the lowest analyst estimate for current quarter earnings per share over the past 30 days, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `lowest_estimate_change_quarterly_eps_30d_short`

Percentage change in the lowest analyst estimate for current quarter earnings per share over the past 30 days, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `lowest_estimate_prior_quarterly_eps_30d_long`

Lowest analyst estimate for current quarter earnings per share from 30 days prior, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.967 (96.70%)
- Value score: Not reported

### `lowest_estimate_prior_quarterly_eps_30d_medium`

Lowest analyst estimate for current quarter earnings per share from 30 days prior, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.967 (96.70%)
- Value score: Not reported

### `lowest_estimate_prior_quarterly_eps_30d_short`

Lowest analyst estimate for current quarter earnings per share from 30 days prior, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.967 (96.70%)
- Value score: Not reported

### `mean_analyst_estimate_prior_quarterly_eps_7d_long`

Mean analyst estimate for current quarter earnings per share from 7 days prior, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9707 (97.07%)
- Value score: Not reported

### `mean_analyst_estimate_prior_quarterly_eps_7d_medium`

Mean analyst estimate for current quarter earnings per share from 7 days prior, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9707 (97.07%)
- Value score: Not reported

### `mean_analyst_estimate_prior_quarterly_eps_7d_short`

Mean analyst estimate for current quarter earnings per share from 7 days prior, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9707 (97.07%)
- Value score: Not reported

### `mean_analyst_recommendation_change_30d_long`

Average change in analyst recommendations over the past 30 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9907 (99.07%)
- Value score: Not reported

### `mean_analyst_recommendation_change_30d_medium`

Average change in analyst recommendations over the past 30 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9907 (99.07%)
- Value score: Not reported

### `mean_analyst_recommendation_change_30d_short`

Average change in analyst recommendations over the past 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9907 (99.07%)
- Value score: Not reported

### `mean_analyst_recommendation_prior_7d_long`

Average analyst recommendation prior to the last 7 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.994 (99.40%)
- Value score: Not reported

### `mean_analyst_recommendation_prior_7d_medium`

Average analyst recommendation prior to the last 7 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.994 (99.40%)
- Value score: Not reported

### `mean_analyst_recommendation_prior_7d_short`

Average analyst recommendation prior to the last 7 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.994 (99.40%)
- Value score: Not reported

### `mean_analyst_revision_quarterly_eps_30d_long`

Average percentage revision in analyst earnings per share estimates for the current fiscal quarter over the past 30 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9315 (93.15%)
- Value score: Not reported

### `mean_analyst_revision_quarterly_eps_30d_medium`

Average percentage revision in analyst earnings per share estimates for the current fiscal quarter over the past 30 days, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9315 (93.15%)
- Value score: Not reported

### `mean_analyst_revision_quarterly_eps_30d_short`

Average percentage revision in analyst earnings per share estimates for the current fiscal quarter over the past 30 days, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9315 (93.15%)
- Value score: Not reported

### `mean_estimate_change_quarterly_eps_30d_long`

Change in the consensus mean FQ1 earnings estimate over the past 30 days, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `mean_estimate_change_quarterly_eps_30d_medium`

Change in the consensus mean FQ1 earnings estimate over the past 30 days, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `mean_estimate_change_quarterly_eps_30d_short`

Change in the consensus mean FQ1 earnings estimate over the past 30 days, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9665 (96.65%)
- Value score: Not reported

### `mean_revisioncluster_analysts_quarterly_eps_long`

Average revision magnitude by analysts in a revision cluster for current quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9 (90.00%)
- Value score: Not reported

### `mean_revisioncluster_analysts_quarterly_eps_long_2`

Mean estimate among analysts in a revision cluster for current quarter earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `mean_revisioncluster_analysts_quarterly_eps_medium`

Average revision magnitude by analysts in a revision cluster for current quarter's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9 (90.00%)
- Value score: Not reported

### `mean_revisioncluster_analysts_quarterly_eps_medium_2`

Mean estimate among analysts in a revision cluster for current quarter earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `mean_revisioncluster_analysts_quarterly_eps_short_2`

Mean estimate among analysts in a revision cluster for current quarter earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `mean_revisioncluster_revision_pct_quarterly_eps_long`

Average percentage revision by analysts in a revision cluster for current quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9 (90.00%)
- Value score: Not reported

### `mean_revisioncluster_revision_pct_quarterly_eps_short`

Average percentage revision by analysts in a revision cluster for the current quarter's earnings over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9 (90.00%)
- Value score: Not reported

### `median_historical_f12m_pe_long_term`

Median historical forward 12‑month price-to-earnings ratio, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8825 (88.25%)
- Value score: Not reported

### `median_historical_f12m_pe_medium_term`

Historical median forward 12-month price-to-earnings ratio for the stock, on the medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8825 (88.25%)
- Value score: Not reported

### `median_historical_f12m_pe_short_term`

Median historical forward 12-month price-to-earnings ratio over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8825 (88.25%)
- Value score: Not reported

### `median_historical_f12m_price_to_earnings_long`

Median historical forward 12-month price-to-earnings ratio over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8845 (88.45%)
- Value score: Not reported

### `median_historical_f12m_price_to_earnings_medium`

Median historical forward 12-month price-to-earnings ratio over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8845 (88.45%)
- Value score: Not reported

### `median_historical_f12m_price_to_earnings_short`

Median historical forward 12-month price-to-earnings ratio over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8845 (88.45%)
- Value score: Not reported

### `model_new_activity_flag_long`

Flag indicating new model-related activity detected, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `model_new_activity_flag_medium`

Flag indicating new model-related activity detected, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `model_new_activity_flag_short`

Flag indicating new model-related activity detected, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `model_score_change_1d_long_term`

Change in the model score over the past 1 day (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_1d_medium_term_3`

Change in the model score over 1 day, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_1d_short_term`

Change in the model score over the past 1 day (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_30d_long_term_2`

Change in the model score over the past 30 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `model_score_change_30d_medium_term`

Change in the model score over the past 30 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `model_score_change_30d_short_term_2`

Change in the model score over the past 30 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `model_score_change_3d_long_term_2`

Change in model score over the past 3 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_3d_medium_term_2`

Change in model score over the past 3 days, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_3d_short_term_2`

Change in model score over the past 3 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_60d_long_term_2`

Change in model score over the past 60 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.991 (99.10%)
- Value score: Not reported

### `model_score_change_60d_medium_term_3`

Change in the model score over 60 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.991 (99.10%)
- Value score: Not reported

### `model_score_change_60d_short_term`

Change in the model score over the past 60 days (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.991 (99.10%)
- Value score: Not reported

### `model_score_change_7d_long_term_2`

Change in model score over the past 7 days, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_7d_medium_term`

Change in the model score over the past 7 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_7d_short_term_2`

Change in model score over the past 7 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `model_score_change_90d_long_term_3`

Change in the model score over 90 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.986 (98.60%)
- Value score: Not reported

### `model_score_change_90d_medium_term`

Change in the model score over the past 90 days (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.986 (98.60%)
- Value score: Not reported

### `model_score_change_90d_short_term_2`

Change in model score over the past 90 days, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.986 (98.60%)
- Value score: Not reported

### `next_year_growth_industry_percentile_earnings_long`

Industry percentile rank of expected earnings growth for the next year, on a long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8058 (80.58%)
- Value score: Not reported

### `next_year_growth_industry_percentile_earnings_medium`

Growth Next Year Industry Percentile based on earnings on medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8058 (80.58%)
- Value score: Not reported

### `next_year_growth_industry_percentile_earnings_short`

Industry percentile of next year’s earnings growth on the short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8058 (80.58%)
- Value score: Not reported

### `next_year_growth_sector_percentile_earnings_long`

Sector percentile rank of expected earnings growth for next fiscal year (FY2), long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8058 (80.58%)
- Value score: Not reported

### `next_year_growth_sector_percentile_earnings_medium`

Sector percentile rank of next year’s expected EPS growth, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8058 (80.58%)
- Value score: Not reported

### `next_year_growth_sector_percentile_earnings_short`

Sector percentile of next year’s earnings growth on the short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8058 (80.58%)
- Value score: Not reported

### `pct_change_from_52week_high_long_term`

Percentage change from the highest price in the past 52 weeks, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_change_from_52week_high_medium_term`

Percentage change from the highest price in the past 52 weeks, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_change_from_52week_high_short_term`

Percentage change from the highest price in the past 52 weeks, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_change_from_52week_low_long_term`

Percentage change from the lowest price in the past 52 weeks, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_change_from_52week_low_medium_term`

Percentage change from the lowest price in the past 52 weeks, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_change_from_52week_low_short_term`

Percentage change from the lowest price in the past 52 weeks, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_diff_200day_moving_average_long_term`

Percentage difference between current price and 200-day moving average, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_diff_200day_moving_average_medium_term`

Percentage difference between current price and 200-day moving average, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_diff_200day_moving_average_short_term`

Percentage difference between current price and 200-day moving average, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_diff_50day_moving_average_long_term`

Percentage difference between current price and 50-day moving average, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_diff_50day_moving_average_medium_term`

Percentage difference between current price and 50-day moving average, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_diff_50day_moving_average_short_term`

Percentage difference between current price and 50-day moving average, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_annual_eps_long`

Percent difference between actual and predicted earnings per share for the most recent year, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9621 (96.21%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_annual_eps_medium`

Percent difference between actual and predicted earnings per share for the most recent year, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9621 (96.21%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_annual_eps_medium_2`

Percent difference between actual and predicted earnings for the last fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9694 (96.94%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_annual_eps_short`

Percent difference between actual and predicted earnings per share for the most recent year, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9621 (96.21%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_annual_revenue_long`

Percent difference between actual and predicted revenue for the last fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9657 (96.57%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_ebitda_long`

Percent difference between actual and predicted EBITDA for the last quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7769 (77.69%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_eps_long`

Percent difference between actual and predicted earnings per share for the most recent quarter, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9616 (96.16%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_eps_long_2`

Percent difference between actual and predicted earnings for the last quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9689 (96.89%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_eps_medium`

Percent difference between actual and predicted earnings per share for the most recent quarter, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9616 (96.16%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_eps_medium_2`

Percentage difference between actual and predicted earnings for the most recent fiscal quarter, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9689 (96.89%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_eps_short`

Percent difference between actual and predicted earnings per share for the most recent quarter, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9616 (96.16%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_eps_short_2`

Realized percentage earnings surprise for the most recently reported quarter versus the consensus at announcement

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9689 (96.89%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_revenue_medium`

Percent difference between actual and predicted revenue for the last quarter, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.961 (96.10%)
- Value score: Not reported

### `pct_diff_actual_vs_predicted_quarterly_revenue_short`

Percent difference between actual and predicted revenue for the last quarter, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.961 (96.10%)
- Value score: Not reported

### `pct_diff_current_vs_historical_pe_long_term`

Difference between the current P/E ratio and the stock’s historical P/E level, on a long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8233 (82.33%)
- Value score: Not reported

### `pct_diff_current_vs_historical_pe_medium_term`

Difference from Historical PE on a medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8233 (82.33%)
- Value score: Not reported

### `pct_diff_current_vs_historical_pe_short_term`

Difference from historical price-to-earnings ratio, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8233 (82.33%)
- Value score: Not reported

### `pct_diff_current_vs_historical_price_to_earnings_long`

Percentage difference between current and historical price-to-earnings ratio over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8319 (83.19%)
- Value score: Not reported

### `pct_diff_current_vs_historical_price_to_earnings_medium`

Percentage difference between current and historical price-to-earnings ratio over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8319 (83.19%)
- Value score: Not reported

### `pct_diff_current_vs_historical_price_to_earnings_short`

Percentage difference between current and historical price-to-earnings ratio over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8319 (83.19%)
- Value score: Not reported

### `peg_ratio_industry_percentile_f12m_long_term`

Percentile rank of the price/earnings-to-growth ratio within the industry for forward 12 months using SmartEstimate, over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7121 (71.21%)
- Value score: Not reported

### `peg_ratio_industry_percentile_f12m_medium_term`

Industry percentile rank of the PEG ratio computed using SmartEstimate-based forward 12-month earnings, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7121 (71.21%)
- Value score: Not reported

### `peg_ratio_industry_percentile_f12m_short_term`

Industry percentile rank of the PEG ratio computed using SmartEstimate-based forward 12-month earnings, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7121 (71.21%)
- Value score: Not reported

### `peg_ratio_mean_fy1_long_term`

Price/earnings-to-growth ratio using mean analyst estimate for the current fiscal year, over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7016 (70.16%)
- Value score: Not reported

### `peg_ratio_mean_fy1_medium_term`

Price/earnings-to-growth ratio using mean analyst estimate for the current fiscal year, over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7016 (70.16%)
- Value score: Not reported

### `peg_ratio_mean_fy1_short_term_2`

Price/earnings-to-growth ratio using mean analyst estimate for current fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7016 (70.16%)
- Value score: Not reported

### `peg_ratio_sector_percentile_f12m_long_term`

Sector percentile of the PEG ratio based on forward 12-month SmartEstimate on the long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7121 (71.21%)
- Value score: Not reported

### `peg_ratio_sector_percentile_f12m_medium_term_2`

Sector percentile rank of the PEG ratio computed using SmartEstimate-based forward 12-month earnings, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7121 (71.21%)
- Value score: Not reported

### `peg_ratio_sector_percentile_f12m_short_term`

Percentile rank within the sector of the SmartEstimate-based PEG ratio using forward 12-month metrics, on the short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7121 (71.21%)
- Value score: Not reported

### `peg_ratio_smartestimate_fy1_long_term`

PEG ratio using the FY1 SmartEstimate (forward P/E divided by expected growth), on a long-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7011 (70.11%)
- Value score: Not reported

### `peg_ratio_smartestimate_fy1_medium_term_2`

Price/Earnings to Growth (PEG) ratio using SmartEstimate for the current fiscal year on a medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7011 (70.11%)
- Value score: Not reported

### `peg_ratio_smartestimate_fy1_short_term`

PEG ratio using the FY1 SmartEstimate (forward P/E divided by expected growth), on a short-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7011 (70.11%)
- Value score: Not reported

### `predicted_surprise_f12m_earnings_long`

Predicted difference between SmartEstimate and consensus for forward 12-month earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `predicted_surprise_f12m_revenue_short`

Predicted difference between SmartEstimate and consensus for forward 12-month revenue, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `predicted_surprise_flag_quarterly_eps_long_2`

Flag indicating the direction or significance of predicted earnings surprise for the current quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `predicted_surprise_flag_quarterly_eps_medium_2`

Flag indicating the direction or significance of predicted earnings surprise for the current quarter, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `predicted_surprise_flag_quarterly_eps_short`

Flag indicating direction or significance of predicted surprise for current quarter's earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `predicted_surprise_fy1_ebitda_medium`

Predicted difference between SmartEstimate and consensus for current fiscal year's EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `predicted_surprise_fy1_revenue_long`

Predicted difference between SmartEstimate and consensus for current fiscal year's revenue, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `predicted_surprise_fy1_revenue_short`

Predicted difference between SmartEstimate and consensus for current fiscal year's revenue, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `predicted_surprise_next_quarter_ebitda_long`

Predicted difference between SmartEstimate and consensus for next quarter's EBITDA, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `predicted_surprise_next_quarter_eps_long`

Predicted difference between SmartEstimate and consensus for next quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_earnings_short`

Predicted surprise as a percent of consensus for forward 12-month earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_ebitda_medium`

Predicted surprise as a percent of consensus for forward 12-month EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_revenue_long`

Predicted surprise as a percent of consensus for forward 12-month revenue, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `predicted_surprise_pct_next_quarter_ebitda_long`

Predicted surprise as a percent of consensus for next quarter's EBITDA, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `predicted_surprise_pct_next_quarter_eps_long`

Predicted surprise as a percent of consensus for next quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `predicted_surprise_pct_next_quarter_revenue_medium`

Predicted surprise as a percent of consensus for next quarter's revenue, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `predicted_surprise_pct_next_year2_earnings_medium`

Predicted surprise as a percent of consensus for the second next fiscal year's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `predicted_surprise_pct_quarterly_ebitda_long`

Predicted surprise as a percent of consensus for current quarter's EBITDA, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `predicted_surprise_pct_quarterly_ebitda_medium`

Predicted surprise as a percent of consensus for current quarter's EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `predicted_surprise_pct_quarterly_eps_long_2`

Percent difference between SmartEstimate and consensus for current quarter earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `predicted_surprise_pct_quarterly_eps_medium`

Predicted surprise as a percent of consensus for current quarter's earnings over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `predicted_surprise_pct_quarterly_eps_short_2`

Predicted surprise as a percent of consensus for current quarter's earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `predicted_surprise_pct_quarterly_revenue_short`

Predicted surprise as a percent of consensus for current quarter's revenue, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `predicted_surprise_quarterly_ebitda_medium`

Predicted difference between SmartEstimate and consensus for current quarter's EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `predicted_surprise_quarterly_eps_long_2`

Predicted earnings surprise for current quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `predicted_surprise_quarterly_eps_medium`

Predicted difference between SmartEstimate and consensus for current quarter's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `predicted_surprise_quarterly_eps_medium_2`

Predicted earnings surprise for current quarter, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `predicted_surprise_quarterly_eps_short`

Predicted difference between SmartEstimate and consensus for current quarter's earnings over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `predicted_surprise_quarterly_eps_short_2`

StarMine Predicted Surprise for current fiscal quarter earnings (typically EPS), measured as SmartEstimate minus consensus mean; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `preferred_earnings_revision_component_long`

Component of the analyst revision score derived from preferred earnings estimate changes (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `preferred_earnings_revision_component_long_term_2`

Model score component derived from analyst revisions and surprises in preferred earnings (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `preferred_earnings_revision_component_long_term_3`

Model score component based on revisions and surprises in preferred earnings, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `preferred_earnings_revision_component_medium_term`

Portion of the model score from revisions and predicted surprises in preferred earnings over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `preferred_earnings_revision_component_medium_term_2`

Model score component derived from analyst revisions and surprises in preferred earnings (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `preferred_earnings_revision_component_medium_term_4`

Component of the model score based on revisions and surprises in preferred earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `preferred_earnings_revision_component_short`

Component of the analyst revision score derived from preferred earnings estimate changes (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `preferred_earnings_revision_component_short_term_2`

Model score component derived from analyst revisions and surprises in preferred earnings (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `preferred_earnings_revision_component_short_term_3`

Model score component derived from analyst revisions and surprises in preferred earnings (short horizon, float type).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_change_30d_long_term`

The stock’s 30-day percentage price change; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_30d_medium_term`

The stock’s percentage price change over the past 30 days

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_30d_short_term`

The stock’s 30-day percentage price change; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx100_30d_long_term`

The stock’s 30-day percentage price change relative to the ASX 100 index (stock return minus index return); long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx100_30d_medium_term`

The stock’s 30-day percentage price change relative to the ASX 100 index; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx100_30d_short_term`

Price change relative to ASX 100 index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx200_30d_long_term`

Price change relative to ASX 200 index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx200_30d_medium_term`

30-day relative performance versus the ASX 200 index, measured as the stock’s percentage price change minus the index’s percentage change; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx200_30d_short_term`

The stock’s 30-day percentage price change relative to the ASX 200 index; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx300_30d_long_term`

Price change relative to ASX 300 index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx300_30d_medium_term`

30-day relative performance versus the ASX 300 index, measured as the stock’s percentage price change minus the index’s percentage change; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx300_30d_short_term`

Price change relative to ASX 300 index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx_all_ord_30d_long_term`

Price change relative to ASX All Ordinaries index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx_all_ord_30d_medium_term`

30-day relative performance versus the ASX All Ordinaries index, measured as the stock’s percentage price change minus the index’s percentage change; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_asx_all_ord_30d_short_term`

The stock’s 30-day percentage price change relative to the ASX All Ordinaries index; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_cac40_30d_long_term`

The stock’s 30-day percentage price change relative to the CAC 40 index; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_cac40_30d_medium_term`

Price change relative to CAC 40 index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_cac40_30d_short_term`

The stock’s 30-day percentage price change relative to the CAC 40 index; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_country_benchmark_30d_long_term`

Price change relative to country benchmark over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `price_change_vs_country_benchmark_30d_medium_term`

Price change relative to country benchmark over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `price_change_vs_country_benchmark_30d_short_term`

Price change relative to country benchmark over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `price_change_vs_dj_stoxx600_30d_long_term`

Price change relative to DJ STOXX 600 index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_dj_stoxx600_30d_medium_term`

Price change relative to DJ STOXX 600 index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_dj_stoxx600_30d_short_term`

Price change relative to DJ STOXX 600 index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_europe_index_30d_long_term`

Percentage change in price relative to the MSCI Europe index over the past 30 days (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_ftse100_30d_long_term`

Price change relative to FTSE 100 index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_ftse100_30d_medium_term`

The stock’s 30-day percentage price change relative to the FTSE 100 index; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_ftse100_30d_short_term`

Stock’s 30-day return minus the FTSE 100’s 30-day return; short-horizon variant

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_hang_seng_30d_long_term`

30-day relative performance versus the Hang Seng index, measured as the stock’s percentage price change minus the index’s percentage change; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_hang_seng_30d_medium_term`

Price change relative to Hang Seng index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_hang_seng_30d_short_term`

Price change relative to Hang Seng index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_industry_benchmark_30d_long_term`

Price change relative to industry benchmark over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `price_change_vs_industry_benchmark_30d_medium_term`

Price change relative to industry benchmark over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `price_change_vs_industry_benchmark_30d_short_term`

Price change relative to industry benchmark over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `price_change_vs_jse_all_share_30d_long_term`

30-day relative performance versus the JSE All Share index, measured as the stock’s percentage price change minus the index’s percentage change; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_jse_all_share_30d_medium_term`

Price change relative to JSE All Share index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_jse_all_share_30d_short_term`

Price change relative to JSE All Share index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_eafe_30d_long_term`

Stock’s 30-day return minus the MSCI EAFE index’s 30-day return; long-horizon variant

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_eafe_30d_medium_term`

The stock’s 30-day percentage price change relative to the MSCI EAFE index; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_eafe_30d_short_term`

Stock’s 30-day return minus the MSCI EAFE index’s 30-day return; short-horizon variant

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_emf_30d_long_term`

Price change relative to MSCI Emerging Markets index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_emf_30d_medium_term`

Price change relative to MSCI Emerging Markets index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_emf_30d_short_term`

Price change relative to MSCI Emerging Markets index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_europe_30d_medium_term`

30-day relative performance versus the MSCI Europe index, measured as the stock’s percentage price change minus the index’s percentage change; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_europe_30d_short_term`

30-day relative performance versus the MSCI Europe index, measured as the stock’s percentage price change minus the index’s percentage change; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_pac_ex_jp_30d_long_term`

30-day relative performance versus the MSCI Pacific ex Japan index, measured as the stock’s percentage price change minus the index’s percentage change; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_pac_ex_jp_30d_medium_term`

Price change relative to MSCI Pacific ex Japan index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_msci_pac_ex_jp_30d_short_term`

Price change relative to MSCI Pacific ex Japan index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_r1000_growth_30d_long_term`

30-day relative performance versus the Russell 1000 Growth index, measured as the stock’s percentage price change minus the index’s percentage change; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_r1000_growth_30d_medium_term`

30-day relative performance versus the Russell 1000 Growth index, measured as the stock’s percentage price change minus the index’s percentage change; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_r1000_growth_30d_short_term`

30-day relative performance versus the Russell 1000 Growth index, measured as the stock’s percentage price change minus the index’s percentage change; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_russell_2000_30d_long_term`

The stock’s 30-day percentage price change relative to the Russell 2000 index; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_russell_2000_30d_medium_term`

Price change relative to Russell 2000 index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_russell_2000_30d_short_term`

Stock’s 30-day return minus the Russell 2000’s 30-day return; short-horizon variant

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_russell_midcap_30d_long_term`

Price change relative to Russell Midcap index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_russell_midcap_30d_medium_term`

Price change relative to Russell Midcap index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_russell_midcap_30d_short_term`

The stock’s 30-day percentage price change relative to the Russell Midcap index; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp400_30d_long_term`

Price change relative to S&P 400 index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp400_30d_medium_term`

Price change relative to S&P 400 index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp400_30d_short_term`

The stock’s 30-day percentage price change relative to the S&P 400 (MidCap) index; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp500_30d_long_term`

Stock’s 30-day return minus the S&P 500’s 30-day return; long-horizon variant

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp500_30d_medium_term`

30-day relative performance versus the S&P 500 index, measured as the stock’s percentage price change minus the index’s percentage change; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp500_30d_short_term`

Price change relative to S&P 500 index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp600_30d_long_term`

Price change relative to S&P 600 index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp600_30d_medium_term`

The stock’s 30-day percentage price change relative to the S&P 600 (SmallCap) index; medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_sp600_30d_short_term`

Price change relative to S&P 600 index over 30 days, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_topix_30d_long_term`

Price change relative to TOPIX index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_topix_30d_medium_term`

Price change relative to TOPIX index over 30 days, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_topix_30d_short_term`

The stock’s 30-day percentage price change relative to the TOPIX (Japan) index; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_tsx_composite_30d_long_term`

Price change relative to TSX Composite index over 30 days, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_tsx_composite_30d_medium_term`

Stock’s 30-day return minus the S&P/TSX Composite index’s 30-day return; medium-horizon variant

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_change_vs_tsx_composite_30d_short_term`

The stock’s 30-day percentage price change relative to the TSX Composite index; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_ebitda_long_2`

Ratio of price to mean analyst estimate for forward 12-month EBITDA, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7581 (75.81%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_ebitda_medium_2`

Ratio of price to mean analyst estimate for forward 12-month EBITDA, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7581 (75.81%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_ebitda_short_term`

Ratio of price to mean analyst estimate for forward 12-month EBITDA (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7581 (75.81%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_eps_long_term`

Ratio of price to mean analyst estimate for forward 12-month earnings per share (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8361 (83.61%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_eps_medium`

Ratio of price to mean analyst estimate for forward 12-month earnings per share (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8361 (83.61%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_eps_short_3`

Ratio of price to mean analyst estimate for forward 12-month earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8361 (83.61%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_revenue_long_term_2`

Ratio of price to mean analyst estimate for forward 12-month revenue (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9776 (97.76%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_revenue_medium_2`

Ratio of price to mean analyst estimate for forward 12-month revenue, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9776 (97.76%)
- Value score: Not reported

### `price_to_mean_estimate_f12m_revenue_short_term`

Ratio of price to mean analyst estimate for forward 12-month revenue (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9776 (97.76%)
- Value score: Not reported

### `price_to_mean_estimate_fy1_earnings_long`

Forward price-to-earnings ratio using mean analyst estimate for current fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8057 (80.57%)
- Value score: Not reported

### `price_to_mean_estimate_fy1_earnings_long_term_2`

Mean estimated price-to-earnings ratio for FY1 earnings, long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8115 (81.15%)
- Value score: Not reported

### `price_to_mean_estimate_fy1_earnings_medium`

Forward price-to-earnings ratio using mean analyst estimate for current fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8057 (80.57%)
- Value score: Not reported

### `price_to_mean_estimate_fy1_earnings_medium_term_2`

Mean Estimated Price-to-Earnings Ratio for the current fiscal year on the medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8115 (81.15%)
- Value score: Not reported

### `price_to_mean_estimate_fy1_earnings_short_term`

Forward price-to-earnings ratio using the consensus mean FY1 earnings estimate, on a short-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8115 (81.15%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_ebitda_long_2`

Ratio of price to mean analyst estimate for next fiscal year EBITDA, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7639 (76.39%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_ebitda_medium_3`

Ratio of price to mean analyst estimate for the year after next EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7639 (76.39%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_ebitda_short_2`

Ratio of price to mean analyst estimate for next fiscal year EBITDA, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7639 (76.39%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_eps_long`

Forward price-to-earnings ratio using mean analyst estimate for the second next fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8413 (84.13%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_eps_long_2`

Ratio of price to mean analyst estimate for earnings in the next fiscal year, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8496 (84.96%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_eps_medium`

Ratio of price to mean analyst estimate for the second next fiscal year earnings per share (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8496 (84.96%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_eps_short_2`

Price-to-earnings ratio based on the mean consensus estimate for fiscal year 2 earnings (forward P/E for FY2), short-term horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8496 (84.96%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_revenue_long_2`

Ratio of price to mean analyst estimate for next fiscal year revenue, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_revenue_medium`

Ratio of price to mean analyst estimate for the second next fiscal year revenue (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `price_to_mean_estimate_next_year2_revenue_short`

Ratio of price to mean analyst estimate for the second next fiscal year revenue (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_ebitda_long_2`

Ratio of price to mean analyst estimate for current fiscal year EBITDA, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7456 (74.56%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_ebitda_medium_3`

Ratio of price to mean analyst estimate for next fiscal year EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7456 (74.56%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_ebitda_short_3`

Ratio of price to mean analyst estimate for next fiscal year EBITDA, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7456 (74.56%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_eps_long_3`

Mean estimated Price-to-Earnings ratio using current fiscal year (FY1) earnings; long-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8149 (81.49%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_eps_medium`

Mean Estimated Price-to-Earnings Ratio for the current fiscal year on the medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8149 (81.49%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_eps_short_2`

Mean estimated price-to-earnings ratio for the current fiscal year (FY1), short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8149 (81.49%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_revenue_long_2`

Ratio of price to mean analyst estimate for current fiscal year revenue, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9701 (97.01%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_revenue_medium_3`

Ratio of price to mean analyst estimate for next fiscal year revenue, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9701 (97.01%)
- Value score: Not reported

### `price_to_mean_estimate_next_year_revenue_short`

Ratio of price to mean analyst estimate for next fiscal year revenue (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9701 (97.01%)
- Value score: Not reported

### `price_to_smartestimate_f12m_earnings_long`

Price‑to‑earnings ratio using the SmartEstimate EPS for the forward 12‑month period

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8263 (82.63%)
- Value score: Not reported

### `price_to_smartestimate_f12m_earnings_medium`

Price to SmartEstimate ratio for forward 12-month earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8347 (83.47%)
- Value score: Not reported

### `price_to_smartestimate_f12m_earnings_short`

Forward price-to-earnings ratio using SmartEstimate for forward 12-month earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8263 (82.63%)
- Value score: Not reported

### `price_to_smartestimate_fy1_earnings_long_term_2`

Ratio of share price to weighted analyst estimate for current fiscal year earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8091 (80.91%)
- Value score: Not reported

### `price_to_smartestimate_fy1_earnings_medium`

Price to SmartEstimate ratio for current fiscal year's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8124 (81.24%)
- Value score: Not reported

### `price_to_smartestimate_fy1_earnings_medium_term`

Forward P/E using the SmartEstimate for FY1 earnings, medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8091 (80.91%)
- Value score: Not reported

### `price_to_smartestimate_fy1_earnings_short_term`

Forward Price-to-Earnings ratio using SmartEstimate for FY1 EPS, short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.8091 (80.91%)
- Value score: Not reported

### `price_to_smartestimate_fy1_ebitda_short`

Price to SmartEstimate ratio for current fiscal year's EBITDA, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.743 (74.30%)
- Value score: Not reported

### `price_to_smartestimate_fy1_revenue_short`

Price to SmartEstimate ratio for current fiscal year's revenue, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9652 (96.52%)
- Value score: Not reported

### `price_to_smartestimate_fy2_earnings_medium`

Price to SmartEstimate ratio for next fiscal year's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8479 (84.79%)
- Value score: Not reported

### `price_to_smartestimate_fy2_ebitda_long`

Price to SmartEstimate ratio for next fiscal year's EBITDA, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7618 (76.18%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_earnings_long`

Ratio of price to analyst-weighted earnings estimate for the forward 12 months, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8347 (83.47%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_earnings_short`

Ratio of price to analyst-weighted earnings estimate for the forward 12 months, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8347 (83.47%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_ebitda_long_2`

Ratio of share price to the weighted analyst EBITDA estimate for the forward 12 months, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7555 (75.55%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_ebitda_medium`

Ratio of price to analyst-weighted EBITDA estimate for the forward 12 months, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7555 (75.55%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_ebitda_short`

Ratio of price to analyst-weighted EBITDA estimate for the forward 12 months, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7555 (75.55%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_revenue_long_3`

Ratio of share price to the weighted analyst revenue estimate for the forward 12 months, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9728 (97.28%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_revenue_medium`

Ratio of price to analyst-weighted revenue estimate for the forward 12 months, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9728 (97.28%)
- Value score: Not reported

### `price_to_weighted_estimate_f12m_revenue_short`

Ratio of price to analyst-weighted revenue estimate for the forward 12 months, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9728 (97.28%)
- Value score: Not reported

### `price_to_weighted_estimate_fy1_earnings_long_3`

Ratio of share price to the weighted analyst earnings estimate for the current fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8124 (81.24%)
- Value score: Not reported

### `price_to_weighted_estimate_fy1_earnings_short_2`

Ratio of share price to the weighted analyst earnings estimate for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8124 (81.24%)
- Value score: Not reported

### `price_to_weighted_estimate_fy1_ebitda_long_2`

Ratio of share price to the weighted analyst EBITDA estimate for the current fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.743 (74.30%)
- Value score: Not reported

### `price_to_weighted_estimate_fy1_ebitda_medium_2`

Ratio of share price to the weighted analyst EBITDA estimate for the current fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.743 (74.30%)
- Value score: Not reported

### `price_to_weighted_estimate_fy1_revenue_long`

Ratio of price to analyst-weighted revenue estimate for the current fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9652 (96.52%)
- Value score: Not reported

### `price_to_weighted_estimate_fy1_revenue_medium`

Ratio of price to analyst-weighted revenue estimate for the current fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9652 (96.52%)
- Value score: Not reported

### `price_to_weighted_estimate_next_year2_earnings_long`

Ratio of price to analyst-weighted earnings estimate for the next fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8479 (84.79%)
- Value score: Not reported

### `price_to_weighted_estimate_next_year2_earnings_short_2`

Ratio of share price to the weighted analyst earnings estimate for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8479 (84.79%)
- Value score: Not reported

### `price_to_weighted_estimate_next_year2_ebitda_medium`

Ratio of share price to the weighted analyst EBITDA estimate for the next fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7618 (76.18%)
- Value score: Not reported

### `price_to_weighted_estimate_next_year2_ebitda_short`

Ratio of price to analyst-weighted EBITDA estimate for the next fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7618 (76.18%)
- Value score: Not reported

### `price_to_weighted_estimate_next_year2_revenue_long`

Ratio of price to analyst-weighted revenue estimate for the next fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9684 (96.84%)
- Value score: Not reported

### `price_to_weighted_estimate_next_year2_revenue_medium`

Ratio of price to analyst-weighted revenue estimate for the next fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9684 (96.84%)
- Value score: Not reported

### `price_to_weighted_estimate_next_year2_revenue_short`

Ratio of price to analyst-weighted revenue estimate for the next fiscal year, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9684 (96.84%)
- Value score: Not reported

### `recommendation_change_component_long`

Component of the analyst revision score based on changes in analyst recommendations (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `recommendation_change_component_long_term`

Component of the model score based on changes in analyst recommendations (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `recommendation_change_component_long_term_4`

Component of the model score based on changes in analyst recommendations, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `recommendation_change_component_medium`

Component of the analyst revision score based on changes in analyst recommendations (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `recommendation_change_component_medium_term`

Component of the model score based on changes in analyst recommendations (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `recommendation_change_component_medium_term_2`

Medium-horizon ARM component score (continuous/percentile) capturing analyst recommendation changes and momentum

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `recommendation_change_component_short`

Component of the analyst revision score based on changes in analyst recommendations (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `recommendation_change_component_short_term`

Component of the model score based on changes in analyst recommendations (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `recommendation_change_component_short_term_2`

Component of the model score based on analyst recommendation changes, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `regional_percentile_rank_decimal_long_term_2`

Decimal representation of the stock's rank within its region based on the model score (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `regional_percentile_rank_decimal_medium_term_2`

Decimal representation of a stock's percentile rank within its region, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `regional_percentile_rank_decimal_short_term`

Decimal representation of a stock's percentile rank within its region over a short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `regional_percentile_rank_decimal_short_term_2`

Decimal representation of a stock's percentile rank within its region, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `revenue_revision_component_long_term`

Component of the overall score derived from revenue estimate revisions and predicted surprises over a long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `revenue_revision_component_long_term_2`

Model score component derived from analyst revisions and surprises in revenue (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

### `revenue_revision_component_long_term_4`

Component of the model score based on revisions and surprises in revenue, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `revenue_revision_component_medium`

Component of the analyst revision score derived from revenue estimate changes (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `revenue_revision_component_medium_term`

Model score component derived from analyst revisions and surprises in revenue (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

### `revenue_revision_component_medium_term_2`

Model score component based on revisions and surprises in revenue, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `revenue_revision_component_short`

Component of the analyst revision score derived from revenue estimate changes (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `revenue_revision_component_short_term_2`

Model score component based on revisions and surprises in revenue, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

### `revenue_revision_component_short_term_3`

Model score component based on revisions and surprises in revenue, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `secondary_earnings_revision_component_long`

Component of the analyst revision score derived from secondary earnings estimate changes (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8556 (85.56%)
- Value score: Not reported

### `secondary_earnings_revision_component_long_term_2`

Model score component based on revisions and surprises in secondary earnings, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8626 (86.26%)
- Value score: Not reported

### `secondary_earnings_revision_component_long_term_3`

Model score component based on revisions and surprises in secondary earnings, long-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `secondary_earnings_revision_component_medium`

Component of the analyst revision score derived from secondary earnings estimate changes (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8556 (85.56%)
- Value score: Not reported

### `secondary_earnings_revision_component_medium_term_2`

Model score component based on revisions and surprises in secondary earnings, medium-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `secondary_earnings_revision_component_medium_term_4`

Component of the model score based on revisions and surprises in secondary earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8626 (86.26%)
- Value score: Not reported

### `secondary_earnings_revision_component_short`

Component of the analyst revision score derived from secondary earnings estimate changes (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8556 (85.56%)
- Value score: Not reported

### `secondary_earnings_revision_component_short_term_3`

Model score component based on revisions and surprises in secondary earnings, short-term.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8626 (86.26%)
- Value score: Not reported

### `secondary_earnings_revision_component_short_term_4`

Component of the model score based on revisions and surprises in secondary earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `sixty_day_pct_diff_actual_vs_predicted_annual_eps_long`

Percent difference between actual and predicted annual earnings per share over the last 60 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9551 (95.51%)
- Value score: Not reported

### `sixty_day_pct_diff_actual_vs_predicted_annual_eps_medium`

Percent difference between actual and predicted annual earnings per share over the last 60 days, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9551 (95.51%)
- Value score: Not reported

### `sixty_day_pct_diff_actual_vs_predicted_annual_eps_short`

Percent difference between actual and predicted annual earnings per share over the last 60 days, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9551 (95.51%)
- Value score: Not reported

### `sixty_day_pct_diff_actual_vs_predicted_quarterly_eps_long`

Percent difference between actual and predicted quarterly earnings per share over the last 60 days, long-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9509 (95.09%)
- Value score: Not reported

### `sixty_day_pct_diff_actual_vs_predicted_quarterly_eps_medium`

Percent difference between actual and predicted quarterly earnings per share over the last 60 days, medium-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9509 (95.09%)
- Value score: Not reported

### `sixty_day_pct_diff_actual_vs_predicted_quarterly_eps_short`

Percent difference between actual and predicted quarterly earnings per share over the last 60 days, short-term horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9509 (95.09%)
- Value score: Not reported

### `smartestimate_change_quarterly_eps_30d_long`

Change in the FQ1 earnings SmartEstimate over the past 30 days (current minus 30 days ago), long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9621 (96.21%)
- Value score: Not reported

### `smartestimate_change_quarterly_eps_30d_medium_2`

Change in the FQ1 earnings SmartEstimate over the past 30 days (current minus 30 days ago), medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9621 (96.21%)
- Value score: Not reported

### `smartestimate_change_quarterly_eps_30d_short`

Change in the FQ1 earnings SmartEstimate over the past 30 days (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9621 (96.21%)
- Value score: Not reported

### `smartestimate_f12m_earnings_long`

StarMine SmartEstimate for forward 12‑month earnings per share

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `smartestimate_f12m_earnings_medium`

StarMine SmartEstimate for forward 12‑month earnings per share

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `smartestimate_f12m_earnings_short`

StarMine SmartEstimate for EPS over the next 12 months (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `smartestimate_f12m_ebitda_medium`

SmartEstimate value for forward 12-month EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `smartestimate_f12m_revenue_short`

SmartEstimate value for forward 12-month revenue, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `smartestimate_fy1_earnings_long`

StarMine SmartEstimate for current fiscal year earnings per share

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `smartestimate_fy1_ebitda_long`

SmartEstimate value for current fiscal year's EBITDA, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `smartestimate_fy1_ebitda_medium`

StarMine SmartEstimate for EBITDA in the current fiscal year (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `smartestimate_fy1_ebitda_short`

StarMine SmartEstimate for EBITDA in the current fiscal year (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8594 (85.94%)
- Value score: Not reported

### `smartestimate_fy1_revenue_medium`

SmartEstimate value for current fiscal year's revenue, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `smartestimate_fy1_revenue_short`

SmartEstimate value for current fiscal year's revenue, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `smartestimate_fy2_ebitda_medium`

SmartEstimate value for next fiscal year's EBITDA, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `smartestimate_fy2_ebitda_short`

StarMine SmartEstimate for EBITDA in the next fiscal year (short horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `smartestimate_fy2_revenue_long`

StarMine SmartEstimate for revenue in the next fiscal year (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `smartestimate_next_quarter_ebitda_medium`

StarMine SmartEstimate for EBITDA in the next fiscal quarter (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `smartestimate_next_quarter_eps_long`

StarMine SmartEstimate for EPS in the next fiscal quarter (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `smartestimate_next_quarter_revenue_long`

StarMine SmartEstimate for revenue in the next fiscal quarter (long horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `smartestimate_next_quarter_revenue_short`

SmartEstimate value for next quarter's revenue, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `smartestimate_prior_quarterly_eps_7d_long`

SmartEstimate for current quarter's earnings as of 7 days prior, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9668 (96.68%)
- Value score: Not reported

### `smartestimate_prior_quarterly_eps_7d_medium_2`

SmartEstimate for current quarter earnings prior to 7 days ago, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9668 (96.68%)
- Value score: Not reported

### `smartestimate_prior_quarterly_eps_7d_short_2`

SmartEstimate for current quarter earnings prior to 7 days ago, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9668 (96.68%)
- Value score: Not reported

### `smartestimate_quarterly_eps_long_2`

StarMine SmartEstimate (weighted consensus) for the company’s FQ1 earnings, long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `smartestimate_quarterly_eps_medium_2`

StarMine SmartEstimate (weighted consensus) for the company’s FQ1 earnings, medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `smartestimate_quarterly_eps_short`

SmartEstimate value for current quarter's earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `smartestimate_quarterly_revenue_medium`

StarMine SmartEstimate for revenue in the current fiscal quarter (medium horizon)

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `stddev_revisioncluster_analysts_quarterly_eps_long`

Standard deviation of analyst estimates in a revision cluster for current quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `stddev_revisioncluster_analysts_quarterly_eps_medium`

Standard deviation of analyst estimates in a revision cluster for current quarter's earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `stddev_revisioncluster_analysts_quarterly_eps_short_2`

Standard deviation of estimates among analysts in a revision cluster for current quarter earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9095 (90.95%)
- Value score: Not reported

### `stddev_smartestimate_analysts_quarterly_eps_long_2`

Standard deviation of analyst estimates included in SmartEstimate for current quarter earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `stddev_smartestimate_analysts_quarterly_eps_medium_2`

Standard deviation of analyst estimates included in SmartEstimate for current quarter earnings, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `stddev_smartestimate_analysts_quarterly_eps_short`

Standard deviation of analyst estimates in SmartEstimate for current quarter's earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9676 (96.76%)
- Value score: Not reported

### `stock_country_percentile_rank_medium`

Percentile rank of the stock within its country based on analyst revision metrics (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `stock_global_percentile_rank_long`

Percentile rank of the stock globally based on analyst revision metrics (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `stock_global_percentile_rank_medium`

Percentile rank of the stock globally based on analyst revision metrics (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `stock_region_rank_decimal_long`

Decimal representation of the stock's rank within its region based on analyst revision metrics (long horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `stock_region_rank_decimal_medium`

Decimal representation of the stock's rank within its region based on analyst revision metrics (medium horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `surprise_pct_annual_earnings_short_horizon`

Percent difference between actual and predicted earnings for the last year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9694 (96.94%)
- Value score: Not reported

### `surprise_pct_annual_ebitda_long_horizon`

Percent difference between actual and predicted EBITDA for the last year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7982 (79.82%)
- Value score: Not reported

### `surprise_pct_annual_ebitda_medium_horizon`

Percent difference between actual and predicted EBITDA for the last year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7982 (79.82%)
- Value score: Not reported

### `surprise_pct_annual_ebitda_short_horizon`

Percent difference between actual and predicted EBITDA for the last year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7982 (79.82%)
- Value score: Not reported

### `surprise_pct_quarterly_ebitda_medium_horizon`

Percent difference between actual and predicted EBITDA for the last quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7769 (77.69%)
- Value score: Not reported

### `surprise_pct_quarterly_ebitda_short_horizon`

Percent difference between actual and predicted EBITDA for the last quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7769 (77.69%)
- Value score: Not reported

### `suspect_data_flag_any_earnings_long`

Flag indicating suspect data in any earnings-related field, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `suspect_data_flag_any_earnings_medium_2`

Flag indicating suspect data in any earnings field, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `suspect_data_flag_any_earnings_short_2`

Flag indicating suspect data in any earnings field, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `suspect_data_flag_model_long`

Indicator flag for potentially unreliable data in the model, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `suspect_data_flag_model_medium`

Indicator flag for potentially unreliable data in the model, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `suspect_data_flag_model_short_2`

Flag indicating suspect data in model fields, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `suspect_data_flag_quarterly_eps_long`

Flag indicating suspect data in current quarter's earnings, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `suspect_data_flag_quarterly_eps_medium_2`

Flag indicating suspect data in current quarter earnings field, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `suspect_data_flag_quarterly_eps_short`

Flag indicating suspect data in current quarter's earnings, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `thirty_day_model_score_change_medium_term`

Change in the model score over the past 30 days, measured over a medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9887 (98.87%)
- Value score: Not reported

### `trailing_four_quarter_pe_long`

Trailing 4 quarters price-to-earnings ratio; long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7345 (73.45%)
- Value score: Not reported

### `trailing_four_quarter_pe_long_term`

Trailing four quarters price-to-earnings ratio on the long horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7317 (73.17%)
- Value score: Not reported

### `trailing_four_quarter_pe_medium`

Trailing four quarters price-to-earnings ratio, medium-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7345 (73.45%)
- Value score: Not reported

### `trailing_four_quarter_pe_medium_term`

Trailing 4 Quarters Price-to-Earnings on medium horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7317 (73.17%)
- Value score: Not reported

### `trailing_four_quarter_pe_short`

Price-to-earnings ratio using the trailing four quarters (TTM) actual earnings; short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7345 (73.45%)
- Value score: Not reported

### `trailing_four_quarter_pe_short_term`

Trailing 4 Quarters Price-to-Earnings on short horizon

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7317 (73.17%)
- Value score: Not reported

### `weighted_earnings_estimate_year2_short`

Weighted analyst estimate of earnings for the next fiscal year (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `weighted_estimate_current_year_earnings_medium`

Analyst-weighted forecast for earnings in the current fiscal year, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `weighted_estimate_current_year_revenue_long`

StarMine SmartEstimate of revenue for the current fiscal year (FY1); long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9879 (98.79%)
- Value score: Not reported

### `weighted_estimate_f12m_ebitda_long`

Analyst-weighted forecast for EBITDA in the forward 12 months, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `weighted_estimate_f12m_ebitda_short_2`

Weighted analyst EBITDA estimate for the forward 12 months, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `weighted_estimate_f12m_revenue_long_2`

Weighted analyst revenue estimate for the forward 12 months, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `weighted_estimate_f12m_revenue_medium`

Analyst-weighted forecast for revenue in the forward 12 months, medium horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `weighted_estimate_fy1_earnings_short_2`

Weighted analyst earnings estimate for the current fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9991 (99.91%)
- Value score: Not reported

### `weighted_estimate_next_quarter2_earnings_medium`

StarMine SmartEstimate of earnings (typically EPS) for the next fiscal quarter (FQ2); medium-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `weighted_estimate_next_quarter2_earnings_short`

StarMine SmartEstimate of earnings (typically EPS) for the next fiscal quarter (FQ2); short-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9719 (97.19%)
- Value score: Not reported

### `weighted_estimate_next_quarter2_ebitda_long`

StarMine SmartEstimate of EBITDA for the next fiscal quarter (FQ2); long-horizon component

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `weighted_estimate_next_quarter2_ebitda_short`

Analyst-weighted forecast for EBITDA in the second upcoming fiscal quarter, short horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7922 (79.22%)
- Value score: Not reported

### `weighted_estimate_next_quarter2_revenue_medium`

Weighted analyst revenue estimate for the second next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9576 (95.76%)
- Value score: Not reported

### `weighted_estimate_next_quarter_earnings_medium_2`

Weighted analyst earnings estimate for the next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `weighted_estimate_next_quarter_ebitda_long_2`

Weighted analyst EBITDA estimate for the next fiscal quarter, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `weighted_estimate_next_quarter_ebitda_medium_2`

Weighted analyst EBITDA estimate for the next fiscal quarter, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `weighted_estimate_next_quarter_ebitda_short_2`

Weighted analyst EBITDA estimate for the next fiscal quarter, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8029 (80.29%)
- Value score: Not reported

### `weighted_estimate_next_year2_earnings_long_2`

Weighted analyst earnings estimate for the next fiscal year, long-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `weighted_estimate_next_year2_earnings_medium_2`

Weighted analyst earnings estimate for the next fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `weighted_estimate_next_year2_ebitda_long`

Analyst-weighted forecast for EBITDA in the next fiscal year, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8578 (85.78%)
- Value score: Not reported

### `weighted_estimate_next_year2_revenue_medium_2`

Weighted analyst revenue estimate for the next fiscal year, medium-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `weighted_estimate_next_year2_revenue_short_2`

Weighted analyst revenue estimate for the next fiscal year, short-term component.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `weighted_estimate_quarterly_earnings_long`

Analyst-weighted forecast for earnings in the next fiscal quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `weighted_estimate_quarterly_earnings_short`

StarMine SmartEstimate for current fiscal quarter earnings per share, short-horizon signal

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `weighted_estimate_quarterly_revenue_long`

Analyst-weighted forecast for revenue in the next fiscal quarter, long horizon.

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

### `weighted_revenue_estimate_quarter_short`

Weighted analyst estimate of revenue for the current fiscal quarter (short horizon).

- Field type: `MATRIX`
- Dataset: `analyst_revision_horizons` (Multi Horizon Analyst Revision Signals)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

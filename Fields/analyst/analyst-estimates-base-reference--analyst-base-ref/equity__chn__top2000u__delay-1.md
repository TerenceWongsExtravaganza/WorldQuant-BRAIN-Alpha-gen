---
dataset_id: "analyst_base_ref"
dataset_name: "Analyst Estimates Base Reference"
category: "Analyst"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 7
generated_at: "2026-12-25T12:23:57+08:00"
---

# Analyst Estimates Base Reference (`analyst_base_ref`) data fields

**Category:** Analyst

This dataset serves as a placeholder or reference point for the foundational data underlying analyst estimates and key performance indicators, without containing any actual financial or market data itself. Its primary function is to facilitate access to industry classifications and essential metadata required for quantitative research, while avoiding penalization for using common base modules in research workflows. Although it does not provide direct content, it enables seamless integration of industry and company classification information, which is crucial for constructing and interpreting analyst-driven signals and for ensuring consistency in backtesting and model development. By supporting the structural backbone for more detailed analyst and KPI datasets, it indirectly aids in the accurate prediction of price movements through proper sector and industry alignment.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 7
- Users: 9
- Alphas generated: 14
- Coverage: 0.8496 (84.96%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `dilution_adjustment_ratio_5`

Adjustment factor used to scale shares or per-share values for dilution under the applicable regime

- Field type: `MATRIX`
- Dataset: `analyst_base_ref` (Analyst Estimates Base Reference)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.8232 (82.32%)
- Value score: Not reported
- Underutilized: yes

### `dilution_adjustment_ratio_6`

Dilution adjustment factor applied to convert between basic and diluted per-share metrics

- Field type: `MATRIX`
- Dataset: `analyst_base_ref` (Analyst Estimates Base Reference)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 9
- Coverage: 0.9376 (93.76%)
- Value score: Not reported
- Underutilized: yes

### `last_close_price_5`

Point-in-time corporate-action-adjusted price of the security used for analytics and per-share calculations

- Field type: `MATRIX`
- Dataset: `analyst_base_ref` (Analyst Estimates Base Reference)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.8232 (82.32%)
- Value score: Not reported
- Underutilized: yes

### `last_close_price_6`

Point-in-time corporate action–adjusted price used for ratios and analytics (not a full historical price series)

- Field type: `MATRIX`
- Dataset: `analyst_base_ref` (Analyst Estimates Base Reference)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9371 (93.71%)
- Value score: Not reported
- Underutilized: yes

### `split_adjustment_factor_3`

Split adjustment ratio effective on splDate

- Field type: `MATRIX`
- Dataset: `analyst_base_ref` (Analyst Estimates Base Reference)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.6662 (66.62%)
- Value score: Not reported
- Underutilized: yes

### `total_shares_issued_5`

Point-in-time number of shares outstanding, without forward/backfill adjustments

- Field type: `MATRIX`
- Dataset: `analyst_base_ref` (Analyst Estimates Base Reference)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.8232 (82.32%)
- Value score: Not reported
- Underutilized: yes

### `total_shares_issued_6`

Point-in-time shares outstanding with no forward/backfill adjustments

- Field type: `MATRIX`
- Dataset: `analyst_base_ref` (Analyst Estimates Base Reference)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 27
- Coverage: 0.9367 (93.67%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

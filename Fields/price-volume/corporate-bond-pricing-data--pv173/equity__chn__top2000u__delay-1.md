---
dataset_id: "pv173"
dataset_name: "Corporate Bond Pricing Data"
category: "Price Volume"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 3
generated_at: "2026-12-25T12:24:08+08:00"
---

# Corporate Bond Pricing Data (`pv173`) data fields

**Category:** Price Volume

This dataset provides a comprehensive suite of equity signals derived from corporate bond pricing data, including z-spread curves, term spreads, and principal component analysis factors such as shift, tilt, and twist. By linking bond market indicators—such as credit risk, yield curve dynamics, and bond-equity return divergences—to related equities, the dataset offers 19 base factors and several variants to predict future stock returns. These factors capture changes in credit conditions, market sentiment, and cross-asset relationships, making the dataset valuable for quantitative models, risk assessment, and alpha generation. Investors and analysts can use these signals to enhance equity selection, construct long-short strategies, and anticipate price movements based on underlying credit market trends.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 3
- Users: 9
- Alphas generated: 19
- Coverage: 1 (100.00%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `pv173_ranksatlas_unit_name`

Atlas unit name

- Field type: `VECTOR`
- Dataset: `pv173` (Corporate Bond Pricing Data)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 17
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `pv173_rawratiosatlas_unit_name_349`

Atlas unit name

- Field type: `VECTOR`
- Dataset: `pv173` (Corporate Bond Pricing Data)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `pv173_zscoresatlas_unit_name`

Atlas unit name

- Field type: `VECTOR`
- Dataset: `pv173` (Corporate Bond Pricing Data)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 16
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "model39"
dataset_name: "Valuation Momentum Data"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 10
generated_at: "2026-12-25T12:22:18+08:00"
---

# Valuation Momentum Data (`model39`) data fields

**Category:** Model

This dataset provide models for the momentums of prices and intrinsic values. It cpmbines separate datasets to make one exceptionally strong stock ranking model

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 10
- Users: 739
- Alphas generated: 2,347
- Coverage: 0.9897 (98.97%)
- Value score: 1

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `mdl39_price_mo_global_rank`

Global-relative 1-100 ranking of the Price Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 44
- Alphas generated: 64
- Coverage: 0.9629 (96.29%)
- Value score: Not reported
- Underutilized: no

### `mdl39_price_mo_industry_component`

Global 1-100 ranking of the Industry Price Momentum Component of the Price Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 42
- Alphas generated: 67
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: no

### `mdl39_price_mo_long_term_component`

Global 1-100 ranking of the Long-Term Price Momentum Component of the Price Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 51
- Alphas generated: 63
- Coverage: 0.9716 (97.16%)
- Value score: Not reported
- Underutilized: no

### `mdl39_price_mo_mid_term_component`

Global 1-100 ranking of the Mid-Term Price Momentum Component of the Price Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 67
- Alphas generated: 95
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mdl39_price_mo_region_rank`

Region-relative 1-100 ranking of the Price Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 42
- Alphas generated: 69
- Coverage: 0.9629 (96.29%)
- Value score: Not reported
- Underutilized: no

### `mdl39_price_mo_short_term_component`

Global 1-100 ranking of the Short-Term Price Momentum Component of the Price Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 128
- Alphas generated: 214
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: no

### `mdl39_val_mo_global_rank`

Global-relative 1-100 ranking of the Val-Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 286
- Alphas generated: 784
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: no

### `mdl39_val_mo_industry_rank`

Industry-relative 1-100 ranking of the Val-Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 254
- Alphas generated: 443
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: no

### `mdl39_val_mo_region_rank`

Region-relative 1-100 ranking of the Val-Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 189
- Alphas generated: 418
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: no

### `mdl39_val_mo_sector_rank`

Sector-relative 1-100 ranking of the Val-Mo model

- Field type: `MATRIX`
- Dataset: `model39` (Valuation Momentum Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 451
- Alphas generated: 1,187
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: no

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

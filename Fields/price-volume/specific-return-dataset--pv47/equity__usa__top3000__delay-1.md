---
dataset_id: "pv47"
dataset_name: "Specific Return Dataset"
category: "Price Volume"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 2
generated_at: "2026-07-24T00:57:34+08:00"
---

# Specific Return Dataset (`pv47`) data fields

**Category:** Price Volume

This dataset provides daily specific returns for global equities, calculated using a proprietary risk model that extends the Barra framework with additional style and industry factors. The data includes returns orthogonal to risk model factors, representing the idiosyncratic or residual component of asset performance. Coverage spans multiple regions and universes, with fields such as Bloomberg ID and specific return percentage. By decomposing total returns into factor-driven and residual parts, this dataset enables researchers and portfolio managers to isolate stock-specific movements, assess alpha generation, and improve risk-adjusted forecasting of price changes.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 2
- Users: 89
- Alphas generated: 182
- Coverage: 1 (100.00%)
- Value score: 1

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `pv47_for_statssimple_only_spret`

Residual (specific/idiosyncratic) daily return for each Asia-region security from the UBER risk model, scaled as a fraction of 1 (e.g., 0.015 = +1.5%)

- Field type: `MATRIX`
- Dataset: `pv47` (Specific Return Dataset)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 48
- Alphas generated: 87
- Coverage: 1 (100.00%)
- Value score: Not reported

### `pv47_spret`

Daily specific (idiosyncratic) residual return from the UBER risk model for each US security; D1 (next-day) variant, values expressed in percentage terms (e.g., 1.5 means +1.5%)

- Field type: `MATRIX`
- Dataset: `pv47` (Specific Return Dataset)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 60
- Alphas generated: 99
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

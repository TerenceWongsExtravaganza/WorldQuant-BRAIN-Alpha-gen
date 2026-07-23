---
dataset_id: "pv149"
dataset_name: "Holidays and Trading Hours Calendar"
category: "Price Volume"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 6
generated_at: "2026-07-24T01:30:15+08:00"
---

# Holidays and Trading Hours Calendar (`pv149`) data fields

**Category:** Price Volume

The Data Explorers dataset provides comprehensive short interest and securities lending data, sourced from the lending desks of major sell-side institutions and large buy-side players globally. It covers metrics such as lendable inventory, utilization rates, borrow demand, loan values, borrow costs, and proprietary sentiment indicators (e.g., DNS, DIPS, DIMV, DSS) at the security, group, and market level. The dataset includes both end-of-day and intraday feeds, with detailed breakdowns by region, asset class, and contributor type. By tracking the supply and demand dynamics of securities lending, as well as short positioning and borrow costs, this dataset offers valuable insights into market sentiment, short squeeze risk, and crowding. These signals are widely used in quantitative strategies to predict price reversals, identify crowded shorts, manage risk, and enhance alpha generation, making it a critical resource for anticipating price movements driven by short interest and lending market activity.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 6
- Users: 6
- Alphas generated: 6
- Coverage: 0.9906 (99.06%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `pv149_dld_1a`

Number of ratings that were initiated.

- Field type: `MATRIX`
- Dataset: `pv149` (Holidays and Trading Hours Calendar)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9836 (98.36%)
- Value score: Not reported

### `pv149_dld_2a`

Number of upgrades.

- Field type: `MATRIX`
- Dataset: `pv149` (Holidays and Trading Hours Calendar)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9799 (97.99%)
- Value score: Not reported

### `pv149_dld_3a`

Number of downgrades.

- Field type: `MATRIX`
- Dataset: `pv149` (Holidays and Trading Hours Calendar)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9801 (98.01%)
- Value score: Not reported

### `pv149_dld_volume`

Total volume.

- Field type: `MATRIX`
- Dataset: `pv149` (Holidays and Trading Hours Calendar)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `pv149_dld_week`

Number of the week.

- Field type: `MATRIX`
- Dataset: `pv149` (Holidays and Trading Hours Calendar)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `pv149_status_5`

Status code representing current state of data/record, e.g., valid, missing, suspended

- Field type: `MATRIX`
- Dataset: `pv149` (Holidays and Trading Hours Calendar)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

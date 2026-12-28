---
dataset_id: "model307"
dataset_name: "Global Sales Allocation Model Data"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 14
generated_at: "2026-12-25T12:21:56+08:00"
---

# Global Sales Allocation Model Data (`model307`) data fields

**Category:** Model

This dataset provides a comprehensive mapping between Reuters Instrument Codes (RIC) and Bloomberg Identifiers (BBID), enabling seamless cross-referencing of securities across two major financial data platforms. By linking these unique identifiers, the dataset facilitates accurate integration of market data, trading information, and analytics from both Bloomberg and Refinitiv sources. This is particularly useful for portfolio managers, analysts, and trading systems that require consistent security identification for aggregation, reconciliation, and analysis. While not directly predictive of price movements, the dataset is essential for ensuring data integrity and enabling robust multi-source financial research and modeling.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 14
- Users: 5
- Alphas generated: 5
- Coverage: 0.6742 (67.42%)
- Value score: 7

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `australia_nz_sales_ratio`

Fraction of total company sales attributed to Australia and New Zealand at the reporting date

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_atlas_unit_name`

Atlas unit name

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6233 (62.33%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_country`

Country Code

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.6233 (62.33%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_cusip`

Point in Time CUSIP

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6233 (62.33%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_axj`

Fraction of total company sales attributed to Asia excluding Japan at the reporting date

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_cnax`

Fraction of total company sales attributed to Mainland China (excluding Hong Kong and Macau) at the reporting date

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_emea`

Fraction of the company's total sales revenue allocated to Europe, Middle East, and Africa (EMEA) region, as a decimal proportion

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_eu`

Fraction of company sales allocated to the European Union excluding Great Britain as a proportion of total revenue

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_gb`

Fraction of the company's total sales allocated to Great Britain (UK) for the given period, expressed as a number between 0 and 1

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_jp`

Fraction of the company’s total sales revenue allocated to Japan as a proportion (0 to 1)

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_latam`

Fraction of the company's total sales revenue allocated to the Latin America and Caribbean region, as a decimal proportion

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_unclassified`

Fraction of the company’s total sales revenue that is unallocated or not classified to any defined geographic region as a proportion (0 to 1)

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sales_pct_us`

Fraction of the company’s total sales revenue allocated to the United States as a proportion (0 to 1)

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.6945 (69.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl307_sector`

Sector

- Field type: `VECTOR`
- Dataset: `model307` (Global Sales Allocation Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6233 (62.33%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

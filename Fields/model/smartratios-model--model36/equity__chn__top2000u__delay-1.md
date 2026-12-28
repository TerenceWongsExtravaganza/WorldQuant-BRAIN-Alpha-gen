---
dataset_id: "model36"
dataset_name: "SmartRatios Model"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 21
generated_at: "2026-12-25T12:22:29+08:00"
---

# SmartRatios Model (`model36`) data fields

**Category:** Model

This dataset provides a comprehensive mapping between Reuters Instrument Codes (RICs) and Bloomberg IDs for securities across global markets. By linking these two widely used security identifiers, the dataset enables seamless integration and cross-referencing of data from different financial data providers. This mapping is essential for portfolio managers, analysts, and quantitative researchers who need to consolidate, validate, or enrich datasets from multiple sources. While not directly predictive of price movements, accurate identifier mapping is a foundational tool for building robust multi-source analytics, backtesting strategies, and ensuring data consistency in quantitative models.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 21
- Users: 49
- Alphas generated: 90
- Coverage: 0.9808 (98.08%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `credit_risk_coverage_score_main`

Float percentile score (0–100) for the coverage component; higher indicates better coverage and lower credit risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 21
- Coverage: 0.9817 (98.17%)
- Value score: Not reported
- Underutilized: yes

### `credit_risk_growth_score_main`

Float percentile score (0–100) for the growth and stability component; higher indicates better growth/stability and lower credit risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 26
- Alphas generated: 63
- Coverage: 0.9718 (97.18%)
- Value score: Not reported
- Underutilized: yes

### `credit_risk_leverage_score_main`

Float percentile score (0–100) for the leverage component; higher indicates better leverage profile and lower credit risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 25
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `credit_risk_liquidity_score_main`

Float percentile score (0–100) for the liquidity component; higher indicates stronger liquidity and lower credit risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 13
- Coverage: 0.9817 (98.17%)
- Value score: Not reported
- Underutilized: yes

### `credit_risk_profitability_score_main`

Float percentile score (0–100) for the profitability component; higher indicates stronger profitability and lower credit risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 43
- Alphas generated: 94
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_letter_rating_numeric_main`

Continuous numeric implied rating score aligned to the letter-grade scale (not a PD%); higher is safer

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 21
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `default_risk_country_percentile_main`

Float 0–100 percentile rank of the company’s 1-year default probability within its country; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `default_risk_global_percentile_main`

Float 0–100 global percentile rank of the company’s 1-year default probability; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `default_risk_industry_percentile_main`

Float 0–100 percentile rank of the company’s 1-year default probability within its region and industry; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9814 (98.14%)
- Value score: Not reported
- Underutilized: yes

### `default_risk_region_percentile_main`

Float 0–100 regional percentile rank of the company’s 1-year default probability; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `default_risk_sector_percentile_main`

Float percentile rank (0–100) within the same region and sector by 1-year default probability; higher means safer

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9817 (98.17%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_country_rank`

Current 1–100 percentile rank by country of the company’s 1-year default probability; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_coverage`

Percentile rank reflecting only the coverage factors of the model; 100 best, 1 worst

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9817 (98.17%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_global_rank`

Current global 1–100 percentile rank of the company’s 1-year default probability based on SmartRatios; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_growth`

Percentile rank reflecting only the growth and stability factors of the model; 100 best, 1 worst

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 17
- Coverage: 0.9718 (97.18%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_industr_rank`

Current 1–100 percentile rank of the company’s 1-year default probability among firms in the same region and industry; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_leverage`

Percentile rank reflecting only the leverage factors of the model; 100 best, 1 worst

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_liquidity`

Percentile rank reflecting only the liquidity factors of the model; 100 best, 1 worst

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9817 (98.17%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_profitability`

Percentile rank reflecting only the profitability factors of the model; 100 best, 1 worst

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 23
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_region_rank`

Current regional 1–100 percentile rank of the company’s 1-year default probability; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9819 (98.19%)
- Value score: Not reported
- Underutilized: yes

### `star_sr_sector_rank`

Current 1–100 percentile rank of the company’s 1-year default probability among firms in the same region and sector; higher values indicate lower default risk

- Field type: `MATRIX`
- Dataset: `model36` (SmartRatios Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9817 (98.17%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

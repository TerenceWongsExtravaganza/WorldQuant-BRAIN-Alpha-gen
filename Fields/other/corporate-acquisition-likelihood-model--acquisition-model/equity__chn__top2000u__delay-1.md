---
dataset_id: "acquisition_model"
dataset_name: "Corporate Acquisition Likelihood Model"
category: "Other"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 15
generated_at: "2026-12-25T12:20:02+08:00"
---

# Corporate Acquisition Likelihood Model (`acquisition_model`) data fields

**Category:** Other

This dataset provides predictive rankings of publicly traded companies most likely to be acquired within the next year. It leverages both advanced natural language processing of global news articles and analysis of structured financial and corporate data, including M&A activity, proxy fights, credit risk, and valuation metrics. By combining text-based signals with fundamental indicators, the model offers percentile scores across global, regional, sector, and industry levels, as well as flags for recent corporate actions. Investors and analysts can use these insights to identify potential takeover targets, anticipate price movements driven by acquisition speculation, and inform event-driven trading strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 15
- Users: 138
- Alphas generated: 216
- Coverage: 0.9961 (99.61%)
- Value score: 4

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `country_percentile_acquisition_likelihood`

Percentile score of M&A target likelihood within the company’s headquarters country (100 = highest, 1 = lowest)

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 12
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `global_company_size_percentile_rank`

Percentile rank of the size component versus all companies globally; 100 = most favorable on size dimension

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 35
- Alphas generated: 53
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `global_credit_quality_percentile_rank`

Percentile rank of the model’s credit-based component versus all companies globally; 100 = strongest, 1 = weakest

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 17
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `global_fundamental_factor_percentile_rank`

Percentile rank of the fundamentals component versus all companies globally; 100 = strongest, 1 = weakest

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 29
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `global_percentile_acquisition_likelihood`

Percentile score from the M&A Target Model versus all companies globally; 100 = highest target likelihood, 1 = lowest

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 18
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `global_text_factor_percentile_rank`

Global percentile rank based on text/news-driven factors in the M&A Target model (100 = highest, 1 = lowest)

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `global_valuation_percentile_rank`

Percentile rank of the valuation component versus all companies globally; 100 = most favorable, 1 = least

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 94
- Alphas generated: 164
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `industry_percentile_acquisition_likelihood`

Percentile score from the M&A Target Model comparing the company to peers in the same Region+Industry; 100 = highest target likelihood, 1 = lowest

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 16
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `region_company_size_percentile_rank`

Percentile rank for the Size component within the M&A Target region set (100 = highest/largest, 1 = lowest)

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 28
- Alphas generated: 33
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `region_credit_quality_percentile_rank`

Percentile rank (1–100) of credit-based factors within the region peer set; higher values indicate stronger credit profile

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `region_fundamental_factor_percentile_rank`

Percentile rank of the fundamentals component versus companies in the same M&A region; 100 = strongest, 1 = weakest

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 15
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `region_percentile_acquisition_likelihood`

Percentile score from the M&A Target Model versus companies in the same M&A region set; 100 = highest target likelihood, 1 = lowest

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 17
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `region_text_factor_percentile_rank`

Percentile rank (1–100) of the model’s text/news factors for the company relative to peers in the same M&A Target region; higher values indicate stronger text-based signals

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `region_valuation_percentile_rank`

Percentile rank of the valuation component versus companies in the same M&A region; 100 = most favorable, 1 = least

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 90
- Alphas generated: 127
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `sector_percentile_acquisition_likelihood`

Percentile score of M&A target likelihood within the Region+Sector peer group (100 = highest, 1 = lowest)

- Field type: `VECTOR`
- Dataset: `acquisition_model` (Corporate Acquisition Likelihood Model)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

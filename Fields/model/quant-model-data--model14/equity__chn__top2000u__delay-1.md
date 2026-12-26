---
dataset_id: "model14"
dataset_name: "Quant Model Data"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 524
generated_at: "2026-12-25T12:19:35+08:00"
---

# Quant Model Data (`model14`) data fields

**Category:** Model

This dataset aggregates a wide range of quantitative metrics and valuation models, focusing on consensus estimates, analyst ratings, institutional forecasts, and historical price data. It includes detailed fields for changes in consensus estimates over various timeframes, analyst sentiment indices, earnings forecasts, valuation ratios, and composite scores that rank securities against their peers. The data is structured to provide insights into market expectations, analyst sentiment, and valuation momentum, making it highly valuable for predicting price movements by identifying securities with strong upward or downward consensus trends, rating changes, and valuation gaps. The comprehensive nature of the dataset allows for robust cross-sectional analysis and can be used to enhance predictive models for stock selection and timing.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 524
- Users: 645
- Alphas generated: 2,274
- Coverage: 0.8642 (86.42%)
- Value score: 3

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `analyst_momentum_composite_score`

Analyst/estimate momentum composite: 0.3*F0031 + 0.2*EST_EM_SCO + 0.3*F0140_SCO + 0.2*GRD_EM_SCO (includes change of revenue)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 14
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `analyst_momentum_composite_score_variant`

Analyst/estimate momentum composite: 0.3*F0031 + 0.2*EST_EM_SCO2 + 0.3*F0140_SCO + 0.2*GRD_EM_SCO (excludes change of revenue)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_consensus_change_rank`

Rank of F0040

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_consensus_change_score`

Score of F0040

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 26
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_consensus_estimate_change_2`

Cooperation level of research institutions

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_consensus_estimate_change_3`

Cooperation level of the research institution

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_rating_shift`

Legal representative

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_rating_shift_rank`

Rank of F0120

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_rating_shift_score`

Score of F0120

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 35
- Alphas generated: 56
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_revenue_change_rank`

Rank of F0090

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_revenue_change_score`

Score of F0090

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 32
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `bimonthly_revenue_estimate_change_2`

Office address

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_consensus_change_rank`

Rank of F0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_consensus_change_score`

Score of F0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 16
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_consensus_estimate_change_2`

Research institution abbreviation

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_consensus_estimate_change_3`

Research institution abbreviation/code

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_revenue_change_rank`

Rank of F0070

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 7
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_revenue_change_score`

Score of F0070

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 13
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_revenue_estimate_change_2`

Full name of the research institution

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `biweekly_revenue_estimate_change_3`

Full name of the research institution

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_data_deviation_degree_no_supplement`

Degree of deviation (includes company report data only) (does not consider supplementary entry)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_data_estimate_count_no_supplement`

Number of contributing analysts/estimates for variant 4 using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_eps_estimate`

Tianyan EPS per share calculated only from company report data

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_eps_estimate_ftm`

The value is only available when the forecast year is the current year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_estimate_coefficient_of_variation`

Coefficient of variation for company-report-based consensus expectations, i.e., sample standard deviation divided by the mean

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_estimate_deviation_ratio`

Normalized difference between Tianyan expectation and consensus expectation per vendor formula: (Tianyan expectation minus consensus expectation) divided by the sum of the absolute value of consensus expectation and 0.5 times consensus expectation over consensus expectation per share

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_estimate_standard_deviation`

Standard deviation of company-report-based Tianyan estimates, excluding samples with less than two months of data

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_highest_eps_estimate`

Highest Tianyan EPS calculated only from company reports

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_lowest_eps_estimate`

Lowest Tianyan EPS calculated only from company report data

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_pe_ratio_estimate`

Closing price divided by Tianyan expectation per share

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `company_pe_ratio_estimate_ftm`

Closing price divided by next 12 months Tianyan expectation per share

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `current_year_net_income_growth_rank`

Industry-relative percentile rank of F0170 on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `current_year_net_income_growth_rate`

Nonbusiness net income divided by average total assets

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `current_year_net_income_growth_score`

Normalized score (0–100) for F0170 (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `disagreement_degree_company_data_no_supplement`

Coefficient of variation of forecasts (variant 4) using only company-reported data; measures degree of disagreement; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `disagreement_degree_no_supplement`

Degree of disagreement (regardless of supplementary entry)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `estimate_coefficient_of_variation`

Coefficient of variation: sample standard deviation divided by the mean consensus

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `estimate_count`

Number of institutions providing profit forecasts

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `estimate_count_all_entries`

Number of contributing analysts excluding supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `estimate_count_recent`

Number of institutions providing profit forecasts

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `estimate_deviation_degree_all_entries`

Deviation degree (regardless of supplementary entry)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `estimate_momentum_score_anaem`

Score of estimated momentum including revenue

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 10
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `estimate_momentum_score_ex_revenue_anaem`

Score of estimated momentum excluding revenue

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `estimate_standard_deviation`

Sample standard deviation of estimates; samples with less than 2 months of data are excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `expected_pe_company_data_no_supplement`

Tianyan expected PE ratio (price divided by Tianyan per-share forecast) using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `expected_pe_next_12m_company_data_no_supplement`

Tianyan expected PE ratio for the next 12 months using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `expected_pe_next_12m_no_supplement`

Tianyan expected forward 12-month PE ratio excluding supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `expected_pe_no_supplement`

Expected price-to-earnings ratio based on Tianyan forecasts, excluding supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `forward_twelve_months_company_data_no_supplement`

Average forecast for the next 12 months (variant 4) using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `forward_twelve_months_estimate`

Tianyan estimate: FTM

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `forward_twelve_months_estimate_current_year`

Forward 12-month average estimate based solely on company reports, available only when the forecast year is the current year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `forward_twelve_months_estimate_no_supplement`

Tianyan forward 12-month forecast excluding supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `ftm_net_income_growth_rank`

Rank of F0160

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `ftm_net_income_growth_rate`

Nonoperating income / average total assets

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `ftm_net_income_growth_score`

Score of F0160

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `highest_company_data_forecast_no_supplement`

Maximum forecast value for variant 4 using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `highest_per_share_company_data_forecast_no_supplement`

Highest per-share Tianyan forecast using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `highest_per_share_forecast_no_supplement`

Highest per-share forecast including supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `industry_hierarchy_level`

Industry hierarchy level

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `industry_hierarchy_level_2`

Industry hierarchical level

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `industry_hierarchy_level_eq_idu`

Industry hierarchical level under the IDU classification

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `lowest_company_data_forecast_no_supplement`

Minimum forecast value for variant 4 using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `lowest_per_share_company_data_forecast_no_supplement`

Lowest per-share Tianyan forecast using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `lowest_per_share_forecast_no_supplement`

Lowest per-share forecast including supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `maximum_estimate_value`

Highest estimate among contributing institutions

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `maximum_estimate_value_all_entries`

Maximum estimate including supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `maximum_estimate_value_recent`

Maximum estimate based solely on company report data

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0020f`

Composite valuation index relative to peers/industry

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 40
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_0101f`

estimates(net profit)-consensus estimates）/（︱consensus estimates︱+0.5*number of total shares）,caculated only by data from company reports.

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0102f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0103f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0120f`

Valuation momentum (recent change in relative valuation)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 210
- Alphas generated: 347
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_0201f`

EPS computed solely from company reports Tianyan EPS

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 48
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: no

### `mdl14_0202f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 40
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: no

### `mdl14_0203f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 38
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0301f`

Forward 12 month EPS computed solely from company reports

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0302f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 5
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0303f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 14
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0401f`

Highest( EPS) ,caculated only by data from company reports

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 10
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0402f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 88
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0403f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 18
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0501f`

lowest( EPS) ,caculated only by data from company reports.

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0502f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0503f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0601f`

Price to earnings ratio using company report based EPS

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0602f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0603f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0701f`

Forward 12 month price to earnings ratio using company report based EPS

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 16
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0702f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_0703f`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_1300f`

One-month estimate change ratio (consensus)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_1t_spe`

Earnings per share of this year (current forecast year)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 22
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: no

### `mdl14_2_d1_2t_spe`

EPS of next year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 91
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_3t_spe`

Earnings per share of the year after next

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_ana_index`

Analyst’s sentiments

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 64
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: no

### `mdl14_2_d1_capitalization`

Total shares

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_close_price`

Latest closing price as of the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 79
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: no

### `mdl14_2_d1_income_mb_t`

Operating revenue of last year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_income_mb_t1`

Operating revenue for the current fiscal year (T1), in millions of currency

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_income_mb_t2`

Operating revenue of next year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_income_mb_t3`

operating revenue of the year after next

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_income_mo_t`

Income from main operation of last year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_net_asset`

Latest net assets (shareholders’ equity) as of publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_net_profit_t`

Consensus net profit for last fiscal year (T)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_net_profit_t1`

Net profit of this year (current forecast year)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 12
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_net_profit_t2`

Net profit of next year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 10
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: no

### `mdl14_2_d1_net_profit_t3`

Net profit of the year after next

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_rating`

Analyst consensus rating score (vendor scale, typically 1 to 5)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_t_spe`

Earnings per share of last year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_target_price`

Average analyst target price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 7
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_target_price_max`

Highest analyst target price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_target_price_min`

Lowest target price among analysts

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2_d1_target_price_space`

Relative gap between target price and current price, (target minus current) divided by current

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 95
- Alphas generated: 156
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2gva_tse`

Simple average of analyst estimates for the second forward horizon/variant

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2mtf_gva_tse`

Forward 12 month average of estimates for variant 2

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 53
- Alphas generated: 195
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: no

### `mdl14_2mun_tse`

Number of analyst estimates for the second forward horizon/variant

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2ocs_me_tse`

Estimate momentum composite score excluding revenue (0–100; higher indicates stronger positive momentum)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 14
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2tw_gva_tse`

Weighted average of analyst estimates for the second forward horizon/variant

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_2vc_tse`

Coefficient of variation standard deviation divided by mean of estimates for variant 2

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_3gva_tse`

Simple average of estimates for variant 3

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_3mtf_gva_tse`

Forward 12 month average of estimates for variant 3

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_3mun_tse`

Number of contributing analyst estimates for variant 3

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_3tw_gva_tse`

Weighted average of estimates for variant 3

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_3vc_tse`

Coefficient of variation of analyst estimates at the third forecast horizon calculated as standard deviation divided by mean indicating dispersion

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_4gva_tse`

Simple unweighted average of analyst estimates at the fourth forecast horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 8
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_4mtf_gva_tse`

estimates:FTM

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 41
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_4mun_tse`

Number of contributing analyst estimates at the fourth forecast horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_4tw_gva_tse`

Tianyan weighted average of analyst estimates at the fourth forecast horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 11
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_4vc_tse`

Coefficient of variation of analyst estimates at the fourth forecast horizon calculated as standard deviation divided by mean

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_anaem_ana_em_sco`

Analyst momentum composite score = 0.3×score of IND_S_FRCST_ + 0.2×EST_EM_SCO + 0.3×F0140_SCO + 0.2×GRD_EM_SCO

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 17
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_anaem_ana_em_sco2`

Analyst momentum composite score variant = 0.3×score of IND_S_FRCST_ + 0.2×EST_EM_SCO2 + 0.3×F0140_SCO + 0.2×GRD_EM_SCO

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 20
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_1t_spe`

Earnings per share estimate for the current fiscal year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 14
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_2t_spe`

Earnings per share estimate for next fiscal year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 12
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_3t_spe`

Earnings per share estimate for the year after next

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual1_rank`

Cross-sectional rank of ACCRUAL1 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual1_score`

Normalized score (0–100) derived from ACCRUAL1; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual2_rank`

Cross-sectional rank of ACCRUAL2 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual2_score`

Score for ACCRUAL2 (accruals measure)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual3_rank`

Cross-sectional rank of ACCRUAL3 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual3_score`

Normalized score (0–100) derived from ACCRUAL3; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual4_rank`

Cross-sectional rank of ACCRUAL4 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual4_score`

Normalized score (0–100) derived from ACCRUAL4; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual5_rank`

Cross-sectional rank of ACCRUAL5 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual5_score`

Normalized score (0–100) derived from ACCRUAL5; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual6_rank`

Cross-sectional rank of ACCRUAL6 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual6_score`

Normalized score (0–100) derived from ACCRUAL6; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual7_rank`

Cross-sectional rank of ACCRUAL7 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual7_score`

Normalized score (0–100) derived from ACCRUAL7; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual8_rank`

Cross-sectional rank of ACCRUAL8 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_accrual8_score`

Normalized score (0–100) derived from ACCRUAL8; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_ana_index`

Analyst’s sentiments

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_capitalization`

Total shares

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_cash1_rank`

Rank of cash flow

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_cash1_score`

score of cash flow

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_cash2_rank`

Rank of cash flow

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_cash2_score`

score of cash flow

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_cash3_rank`

Rank of cash flow

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_cash3_score`

score of cash flow

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_close_price`

The stock’s closing price on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 22
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_eq1_rank`

Cross-sectional rank of earnings quality (EQ1)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_eq1_score`

Score of erning quality

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_eq2_rank`

Rank of erning quality

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_eq2_score`

Score of erning quality

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_eq_rank`

Rank of earning quality

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_eq_score`

Score of erning quality

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_exclusions1_rank`

Rank of special item

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_exclusions1_score`

Score of special item

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_exclusions_rank`

Cross-sectional rank of special items (exclusions)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_exclusions_score`

Score of special item

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0010_chg_rank`

change of f0010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0010_chg_score`

change of f0010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0010_score`

Normalized score for F0010 on a 0–100 scale, top 1 percent equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0020_chg_rank`

change of f0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0020_chg_score`

change of f0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0020_score`

Score of F0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0040_chg_rank`

Cross-sectional rank based on the change in F0040

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0040_chg_score`

Normalized score (0–100) for the change in F0040

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0040_score`

Normalized score for F0040 on a 0–100 scale, top 1 percent equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0060_chg_rank`

rank of change of f0060

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0060_chg_score`

score of change of f0060

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0060_score`

Normalized score (0–100) of F0060; top 1% get 100; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0120_score`

Normalized 0–100 score for the F0120 metric; top 1% mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0130_score`

Normalized 0–100 score for F0130; top 1% mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0140_score`

Normalized 0–100 score for F0140; top 1% mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0150_chg_rank`

Rank of change of f0150

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0150_chg_score`

Normalized score (0–100) for the change in F0150

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0150_score`

Normalized score (0–100) for F0150 (NOA turnover)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0160_score`

Normalized 0–100 score for F0160

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0170_score`

Normalized 0–100 score for F0170

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_f0180_score`

Score of f0180

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_ghc_0100f`

Change of receivable / total assets

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_ghc_0200f`

Change of inventory / total assets

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_ghc_0400f`

Change in the ratio of fixed assets to total assets

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_ghc_0510f`

Change of f0150

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_ghc_0600f`

Change in payable to total assets ratio

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_income_mb_t`

Operating revenue of last year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_income_mb_t1`

operating revenue of this year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_income_mb_t2`

operating revenue of next year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_income_mb_t3`

operating revenue of the year after next

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_income_mo_t`

Income from main operation of last year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_net_asset`

Latest net assets (shareholders’ equity) as of the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_net_profit_t`

Net profit for last fiscal year (actual)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_net_profit_t1`

Net profit estimate for the current fiscal year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_net_profit_t2`

Net profit estimate for next fiscal year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_net_profit_t3`

Net profit estimate for the year after next

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_operating1_rank`

Rank of operating items

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_operating1_score`

Score of operating items

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_operating_rank`

Rank of operating items

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_operating_score`

Score of operating items

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_rating`

Concensus ratings

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_t_spe`

Earnings per share for last fiscal year (actual)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_target_price`

Average consensus target price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_target_price_max`

Highest analyst target price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_target_price_min`

Minimum analyst target price for the stock as of the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_d1_target_price_space`

Implied return: (consensus target price − current price) / current price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_0510f`

Net operating assets turnover (NOA turnover)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_0610f`

Nonoperating income divided by average total assets

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_0710f`

Net income growth rate for the current fiscal year

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_0810f`

Forecasted net income growth rate for next fiscal year (N+1)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_0910f`

Forecasted net income growth rate for the year after next (N+2)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_f0150_rank`

Cross-sectional rank of F0150 (NOA turnover)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: no

### `mdl14_eq_idu_d1_f0160_rank`

Cross-sectional percentile rank of F0160 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_f0170_rank`

Cross-sectional percentile rank of F0170 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_eq_idu_d1_f0180_rank`

Cross-sectional percentile rank (1–100) of F0180 within the relevant industry on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_avg_wt2_raw`

Weighted average of analyst estimates raw unadjusted by actuals for the second horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_avg_wt3_raw`

Weighted average of analyst estimates raw unadjusted by actuals for the third horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_avg_wt4_raw`

Weighted average of analyst estimates raw unadjusted by actuals for the fourth horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_avg_wt_raw`

Weighted average of analyst estimates raw unadjusted by actuals for the base horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_max`

Maximum value among analyst estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_max2`

Maximum of the forecast estimates for the underlying indicator in variant 2 on the given date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_max3`

Maximum of the forecast estimates for the underlying indicator in variant 3

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_max4`

Maximum analyst estimate at the fourth forecast horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_min`

Minimum value among analyst estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_min2`

Minimum of the forecast estimates for the underlying indicator in variant 2 on the given date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_min3`

Minimum of the forecast estimates for the underlying indicator in variant 3

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_min4`

Minimum analyst estimate at the fourth forecast horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_stdevp`

Standard deviation of analyst estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_stdevp2`

Standard deviation of estimates for variant 2

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_stdevp3`

Standard deviation of estimates for variant 3

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_est_stdevp4`

Standard deviation of analyst estimates at the fourth forecast horizon

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_f0031_rank`

Percentile rank of F0031 across securities on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_f0190_rank`

Industry-relative percentile rank (1–100) of F0190 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_f0200_rank`

Industry-relative percentile rank (1–100) of F0200 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 21
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_f0210_rank`

Industry-relative percentile rank (1–100) of F0210 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 32
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_frcst_0100f`

1-week change in consensus estimate: (current consensus − consensus 1 week ago) / (consensus 1 week ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_0200f`

2-week change in consensus estimate: (current consensus − consensus 2 weeks ago) / (consensus 2 weeks ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 37
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_0300f`

1-month change in consensus estimate: (current consensus − consensus 1 month ago) / (consensus 1 month ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_0400f`

2-month change in consensus estimate: (current consensus − consensus 2 months ago) / (consensus 2 months ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 17
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_0500f`

3-month change in consensus estimate: (current consensus − consensus 3 months ago) / (consensus 3 months ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_0600f`

1-week change in revenue consensus estimate using the same ratio form as F0010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_0700f`

2-week change in revenue consensus estimate using the same ratio form as F0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0010f`

Three-month change in consensus revenue estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0100f`

One-week change in consensus estimates: (current consensus − consensus 1 week ago) / (consensus 1 week ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0110f`

One-month change in analyst ratings (scale: 1=Strong Buy, 2=Buy, 3=Hold, 4=Sell, 5=Strong Sell)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0200f`

Two-week change in consensus estimates: (current consensus − consensus 2 weeks ago) / (consensus 2 weeks ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0210f`

Two-month change in analyst ratings (same 1–5 scale)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0300f`

A month’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates a month ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0310f`

Three-month change in analyst ratings (same 1–5 scale)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0400f`

2 months’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates 2 months ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0410f`

Target-price gap: (target price − current price) / current price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0500f`

3 months’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates 3 months ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 15
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0600f`

One-week change in consensus revenue estimates: (current consensus − consensus 1 week ago) / (consensus 1 week ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0700f`

Two-week change in consensus revenue estimates: (current consensus − consensus 2 weeks ago) / (consensus 2 weeks ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0800f`

a month’s change of the consensus estimates(revenue)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_0900f`

Two-month change in consensus revenue estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0010_rank`

Cross-sectional percentile rank of F0010 (1–100; higher = larger positive revision)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0020_rank`

Cross-sectional percentile rank of F0020 (1–100; higher = better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 7
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0030_rank`

Cross-sectional percentile rank of F0030 (1–100; higher = better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0040_rank`

Cross-sectional percentile rank of F0040 (1–100; higher = better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0050_rank`

Cross-sectional percentile rank of F0050 (1–100; higher = better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0060_rank`

Cross-sectional percentile rank of F0060 (1–100; higher = better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0070_rank`

Cross-sectional percentile rank of F0070 (1–100; higher = better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0080_rank`

Rank of f0080

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0090_rank`

Percentile rank of F0090 across securities on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0100_rank`

Percentile rank of F0100 across securities on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0110_rank`

Percentile rank of F0110 across securities on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0120_rank`

Percentile rank of F0120 across securities on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0130_rank`

Percentile rank of F0130 across securities on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_f0140_rank`

Percentile rank of F0140 across securities on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 29
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0010f`

Normalized score (0–100) of F0100; top 1% equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 12
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0100f`

Normalized score of F0010 (0–100; top 1% = 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0110f`

Normalized score (0–100) of F0110; top 1% equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0200f`

Normalized score of F0020 (0–100; top 1% = 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0210f`

Normalized score (0–100) of F0120; top 1% equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0300f`

Normalized score of F0030 (0–100; top 1% = 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0310f`

Normalized score (0–100) of F0130; top 1% equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0400f`

Normalized score of F0040 (0–100; top 1% = 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 18
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: no

### `mdl14_frcst_anaem_ocs_0410f`

Normalized score (0–100) of F0140; top 1% equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0500f`

Normalized score of F0050 (0–100; top 1% = 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 50
- Alphas generated: 115
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: no

### `mdl14_frcst_anaem_ocs_0600f`

Normalized score of F0060 (0–100; top 1% = 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0700f`

Normalized score of F0070 (0–100; top 1% = 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0800f`

Score of f0080,top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_frcst_anaem_ocs_0900f`

Normalized score (0–100) of F0090; top 1% equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_gva_tse`

Simple average of analyst consensus estimates for the indicator

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_hist_h2_d1_ana_em_sco`

Weighted analyst EM score: 0.3×F0031 + 0.2×EST_EM_SCO + 0.3×F0140_SCO + 0.2×GRD_EM_SCO (includes revenue change)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 29
- Alphas generated: 37
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_hist_h2_d1_ana_em_sco2`

Weighted analyst EM score variant: 0.3×F0031 + 0.2×EST_EM_SCO2 + 0.3×F0140_SCO + 0.2×GRD_EM_SCO (excludes revenue change)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 81
- Alphas generated: 145
- Coverage: 0.7802 (78.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_hist_h_d1_ana_em_sco`

Weighted composite analyst/estimate momentum score = 0.3*F0031 + 0.2*EST_EM_SCO + 0.3*F0140_SCO + 0.2*GRD_EM_SCO; includes revenue change

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 23
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_hist_h_d1_ana_em_sco2`

Weighted composite analyst/estimate momentum score = 0.3*F0031 + 0.2*EST_EM_SCO2 + 0.3*F0140_SCO + 0.2*GRD_EM_SCO; excludes revenue change

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_mtf_gva_tse`

estimates:FTM

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 25
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_mun_tse`

Number of analyst estimates contributing to the consensus

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 5
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_ocs_0020f`

Industry-relative normalized score (0–100) of F0200; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 124
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_ocs_0120f`

Industry-relative normalized score (0–100) of F0210; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 81
- Alphas generated: 200
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_ocs_0510f`

Score of F0150

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 35
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_ocs_0610f`

Score of F0160

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_ocs_0710f`

Industry-relative normalized score (0–100) of F0170; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_ocs_0810f`

Industry-relative normalized score (0–100) of F0180; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_ocs_0910f`

Industry-relative normalized score (0–100) of F0190; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_ocs_1300f`

Normalized score (0–100) of F0031; top 1% equals 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 9
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_ocs_me_drg`

Ratings momentum score (0–100; top 1% equals 100)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_ocs_me_tse`

Estimate momentum composite score including revenue dimensions (0–100; higher indicates stronger positive momentum)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank`

model estimate by vendor

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank2`

Cross sectional percentile rank 1–100 of the variant 2 Tianyan measure, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank3`

Cross sectional percentile rank 1–100 of the variant 3 Tianyan measure, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 12
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank4`

Cross sectional percentile rank 1–100 higher is better of the horizon four Tianyan measure on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0010f`

3 months’s change of the consensus estimates(revenue)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0100f`

One week change in consensus estimates scaled by shares: (consensus − consensus a week ago) / (consensus a week ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0110f`

One-month change in ratings; rating scale: 1=strong buy, 2=buy, 3=hold, 4=sell, 5=strong sell

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0200f`

Two week change in consensus estimates scaled by shares: (consensus − consensus 2 weeks ago) / (consensus 2 weeks ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0210f`

2 months’s change of ratings

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0300f`

A month’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates a month ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0310f`

Three-month change in analyst ratings/recommendations (rating momentum over the past 3 months)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0400f`

2 months’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates 2 months ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0410f`

Target-price premium: (target price − current price) / current price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0500f`

3 months’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates 3 months ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0600f`

One-week change in consensus revenue estimates, computed as (current consensus − consensus one week ago) / (consensus one week ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0700f`

Two-week change in consensus revenue estimates, computed as (current consensus − consensus two weeks ago) / (consensus two weeks ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0800f`

a month’s change of the consensus estimates(revenue)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_0900f`

2 months’s change of the consensus estimates(revenue)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_f0010_rank`

Cross-sectional percentile rank of F0010 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_f0020_rank`

Cross-sectional percentile rank of F0020 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_f0040_rank`

Cross-sectional percentile rank of F0040 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_f0060_rank`

Cross-sectional rank of F0060 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_f0120_rank`

Rank of f0120

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_f0130_rank`

Cross-sectional percentile rank of F0130 on the publication date (higher indicates more positive rating momentum)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_eq_idu_d1_f0140_rank`

Cross-sectional percentile rank of F0140 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.912 (91.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_0100f`

1-week change in consensus estimates: (current consensus − consensus a week ago) / (consensus a week ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_0200f`

2-week change in consensus estimates: (current consensus − consensus 2 weeks ago) / (consensus 2 weeks ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 9
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_0300f`

1-month change in consensus estimates: (current consensus − consensus a week ago) / (consensus a month ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 59
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: no

### `mdl14_rank_pm_d1_0400f`

2-month change in consensus estimates: (current consensus − consensus a week ago) / (consensus 2 months ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_0500f`

3-month change in consensus estimates: (current consensus − consensus a week ago) / (consensus 3 months ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 6
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_f0010_rank`

Cross-sectional percentile rank of F0010 (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_f0020_rank`

Cross-sectional percentile rank of F0020 (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 11
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_f0030_rank`

Cross-sectional percentile rank of F0030 (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 60
- Alphas generated: 167
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: no

### `mdl14_rank_pm_d1_f0050_rank`

Cross-sectional percentile rank of F0050 (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 22
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_ocs_0100f`

Normalized score (0–100) for F0010; top 1% mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 43
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: no

### `mdl14_rank_pm_d1_ocs_0200f`

Normalized score (0–100) for F0020; top 1% mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_pm_d1_ocs_0300f`

Normalized score (0–100) for F0030; top 1% mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 54
- Alphas generated: 213
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: no

### `mdl14_rank_pm_d1_ocs_0500f`

Normalized score (0–100) for F0050; top 1% mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 36
- Coverage: 0.9273 (92.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0010f`

Three-month change in consensus revenue estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 12
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0100f`

One-week change in consensus estimates, normalized by prior-week consensus plus 0.5 times total shares

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 10
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0110f`

One-month change in ratings; for single ratings, 1.00=strong buy, 2.00=buy, 3.00=hold, 4.00=sell, 5.00=strong sell

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0200f`

Two-week change in consensus estimates, normalized by two-weeks-ago consensus plus 0.5 times total shares

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 20
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_rank_rv_idu_0210f`

Two-month change in ratings

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 16
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0300f`

A month’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates a month ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 22
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0400f`

2 months’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates 2 months ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 15
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0410f`

(Target price − current price) / current price

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 26
- Alphas generated: 45
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0500f`

3 months’s change of the consensus estimates: (consensus estimates- consensus estimates a week ago)/( consensus estimates 3 months ago+0.5*number of total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0600f`

One-week change in revenue consensus estimates, normalized by prior-week revenue consensus plus 0.5 times total shares

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0700f`

Two-week change in consensus revenue estimates, calculated as (current consensus estimate − consensus estimate 2 weeks ago) / (consensus estimate 2 weeks ago + 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 16
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0800f`

One-month change in consensus revenue estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_0900f`

Two-month change in consensus revenue estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 13
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0020_rank`

Cross-sectional rank of F0020 on the date, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 14
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0030_rank`

Cross-sectional rank of F0030 on the date, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0040_rank`

Cross-sectional rank of F0040 on the date, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0050_rank`

Cross-sectional rank of F0050 on the date, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0060_rank`

Cross-sectional rank of F0060 on the date, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0070_rank`

Rank of F0070

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0080_rank`

Rank of F0080

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 20
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0090_rank`

Rank of F0090

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 17
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0100_rank`

Rank of F0100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 10
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0110_rank`

Rank of F0110

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0120_rank`

Rank of F0120

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0130_rank`

Rank of F0130

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_f0140_rank`

Rank of F0140

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0010f`

Score of F0100; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 16
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0110f`

Score of F0110; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0200f`

Score of F0020 on a 0–100 scale, top 1 percent mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 7
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0210f`

Score of F0120; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 24
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0300f`

Score of F0030 on a 0–100 scale, top 1 percent mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0310f`

Score of F0130; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0400f`

Score of F0040 on a 0–100 scale, top 1 percent mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 19
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0410f`

Score of F0140; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0500f`

Score of F0050 on a 0–100 scale, top 1 percent mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0600f`

Score of F0060 on a 0–100 scale, top 1 percent mapped to 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0700f`

Score of F0070; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 21
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0800f`

Score of F0080; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 13
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rank_rv_idu_ocs_0900f`

Score of F0090; top 1% get 100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_0510f`

CAGR of the next 3 years

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 31
- Alphas generated: 73
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl14_rv_idu_0610f`

Net income growth rate of FTM (forward 12 months)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_0710f`

Net income growth rate for the current fiscal year (year-over-year)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_0810f`

Net income growth rate for next fiscal year (year-over-year)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_0910f`

Net income growth rate for the year after next (year-over-year)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_f0150_rank`

Rank of F0150

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 4
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_f0160_rank`

Rank of F0160

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 20
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_f0170_rank`

Industry-relative percentile rank (1–100) of F0170 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_rv_idu_f0180_rank`

Industry-relative percentile rank (1–100) of F0180 on the publication date; higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 15
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_score`

Vendor-provided normalized score (0–100) for the signal

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: no

### `mdl14_score2`

Normalized score 0–100 of the variant 2 Tianyan measure, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 4
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_score3`

Normalized score 0–100 of the variant 3 Tianyan measure, higher is better

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_score4`

Normalized score 0–100 higher is better for the horizon four Tianyan measure

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_tw_gva_tse`

Weighted average of analyst consensus estimates for the indicator

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 9
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `mdl14_vc_tse`

Coefficient of variation (dispersion) of analyst estimates

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `minimum_estimate_value`

Lowest estimate among contributing institutions

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `minimum_estimate_value_all_entries`

Minimum estimate including supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `minimum_estimate_value_recent`

Minimum estimate based solely on company report data

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `monthly_consensus_change_rank`

Rank of F0030

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_consensus_change_score`

Score of F0030

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_consensus_estimate_change_2`

Type of research institution

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_consensus_estimate_change_3`

Type/category of the research institution

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `monthly_rating_shift`

Business scope

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_rating_shift_rank`

Rank of F0110

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_rating_shift_score`

Score of F0110

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_revenue_change_rank`

Rank of F0080

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_revenue_change_score`

Score of F0080

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 17
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `monthly_revenue_estimate_change_2`

Registered address

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `next_year_net_income_growth_rank`

Industry-relative percentile rank of F0180 on the publication date (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `next_year_net_income_growth_rate`

Investment income divided by average total assets

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `next_year_net_income_growth_score`

Normalized score (0–100) for F0180 (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `one_month_consensus_change_anaem`

Type of research institution

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_consensus_change_rank_anaem`

Rank of F0030

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_consensus_change_score_anaem`

Score of F0030

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_rating_change_anaem`

Business scope

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_rating_change_rank_anaem`

Rank of F0110

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_rating_change_score_anaem`

Score of F0110

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_revenue_consensus_change_anaem`

Registered address

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_revenue_consensus_change_rank_anaem`

Rank of F0080

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_month_revenue_consensus_change_score_anaem`

Normalized score (0–100) of F0080

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_week_consensus_change`

Research institution name (short)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_week_consensus_change_rank`

Rank of F0010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_week_consensus_change_score`

Score of F0010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_week_revenue_consensus_change_anaem`

Default display time (n days later)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_week_revenue_consensus_change_rank_anaem`

Rank of F0060

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `one_week_revenue_consensus_change_score_anaem`

Score of F0060

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `peer_rank_primary`

Rank of F0010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `peer_rank_quaternary`

Cross-sectional percentile rank (higher is better) of F3010 for variant 4 on the given date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `peer_rank_secondary`

Cross-sectional rank of F1010 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `peer_rank_tertiary`

Cross-sectional rank of F2010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `peer_score_primary`

Score of F0010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `peer_score_quaternary`

Normalized score (0–100; higher is better) corresponding to F3010 for variant 4

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `peer_score_secondary`

Normalized score for F1010 on the publication date

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `peer_score_tertiary`

Score of F2010

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `per_share_company_data_forecast_next_12m_no_supplement`

Tianyan per-share forecast for the next 12 months using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `per_share_company_data_forecast_no_supplement`

Tianyan per-share forecast (EPS-like) using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `per_share_forecast_next_12m_no_supplement`

Per-share Tianyan forecast for the next 12 months, excluding supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `per_share_forecast_no_supplement`

Tianyan per-share forecast excluding supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_consensus_change_rank`

Rank of F0050

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_consensus_change_score`

Score of F0050

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_consensus_estimate_change_2`

Default display level

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_consensus_estimate_change_3`

Default display level

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_rating_shift`

General manager

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_rating_shift_rank`

Rank of F0130

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_rating_shift_score`

Score of F0130

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_revenue_change_rank`

Rank of F0100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_revenue_change_score`

Score of F0100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 12
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `quarterly_revenue_estimate_change_2`

Registered capital

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `rating_momentum_score_anaem`

Score of rating momentum

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `raw_weighted_average_estimate`

Raw (unnormalized) value of the weighted average forecast (EST_AVG_WT)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `raw_weighted_average_estimate_recent`

Raw (unnormalized) value of the weighted average forecast for variant 2 (EST_AVG_WT2)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `raw_weighted_mean_company_data_no_supplement`

Raw (unnormalized) value of the weighted average forecast for variant 4 (EST_AVG_WT4)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `raw_weighted_mean_estimate_all_entries`

Raw (unnormalized) value of the weighted average forecast for variant 3 (EST_AVG_WT3)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `security_status_code`

Security status/classification (e.g., active/listed, suspended, delisted)

- Field type: `MATRIX`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.7129 (71.29%)
- Value score: Not reported
- Underutilized: yes

### `simple_average_estimate`

Simple average of estimates (consensus)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `simple_average_estimate_recent`

3-month window simple average after dropping outdated data

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `simple_mean_company_data_no_supplement`

Simple (unweighted) average of forecasts for variant 4 using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `simple_mean_estimate_all_entries`

Simple average estimate including supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `standard_deviation_company_data_no_supplement`

Standard deviation of forecast estimates (variant 4) using only company-reported data; supplemental entries excluded; unit same as estimate

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `standard_deviation_no_supplement`

Standard deviation of Tianyan estimates including supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `target_price_gap_rank`

Rank of F0140

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `target_price_gap_ratio`

Innovative business logo

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `target_price_gap_score`

Score of F0140

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `target_vs_current_price_ratio_anaem`

Innovative business logo

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `target_vs_current_price_ratio_rank_anaem`

Rank of F0140

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `target_vs_current_price_ratio_score_anaem`

Normalized score (0–100) of F0140

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_consensus_change_anaem`

Default display level

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_consensus_change_rank_anaem`

Cross-sectional percentile rank (1–100) of F0050

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_consensus_change_score_anaem`

Score of F0050

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_rating_change`

Three-month change in ratings

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `three_month_rating_change_anaem`

General manager

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_rating_change_rank_anaem`

Rank of F0130

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_rating_change_score_anaem`

Score of F0130

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_revenue_consensus_change_anaem`

Registered capital

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_revenue_consensus_change_rank_anaem`

Cross-sectional percentile rank (1–100) of F0100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_month_revenue_consensus_change_score_anaem`

Score of F0100

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `three_year_cagr_forecast`

NOA turnover

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 12
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `three_year_cagr_forecast_rank`

Rank of F0150

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `three_year_cagr_forecast_score`

Score of F0150

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 12
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `tianyan_forecast_consensus_change_anaem`

+ 0.5 × total shares)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `tianyan_forecast_consensus_change_rank_anaem`

Rank of F0031

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `tianyan_forecast_consensus_change_score_anaem`

Score of F0031

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_consensus_change_anaem`

Cooperation level of research institutions

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_consensus_change_rank_anaem`

Rank of F0040

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_consensus_change_score_anaem`

Score of F0040

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_rating_change_anaem`

Legal representative

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_rating_change_rank_anaem`

Cross-sectional percentile rank (1–100) of F0120

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_rating_change_score_anaem`

Score of F0120

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_revenue_consensus_change_anaem`

Office address

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_revenue_consensus_change_rank_anaem`

Cross-sectional percentile rank (1–100) of F0090

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_month_revenue_consensus_change_score_anaem`

Score of F0090

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_week_consensus_change`

Research institution abbreviation

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_week_consensus_change_rank_anaem`

Rank of F0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_week_consensus_change_score_anaem`

Normalized score (0–100) of F0020

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_week_revenue_consensus_change_anaem`

Full name of the research institution

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_week_revenue_consensus_change_rank_anaem`

Rank of F0070

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `two_week_revenue_consensus_change_score_anaem`

Score of F0070

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7928 (79.28%)
- Value score: Not reported
- Underutilized: yes

### `validity_flag_tianyan`

Validity flag for the record (1=valid, 0=invalid)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `valuation_index`

Valuation index measure

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `valuation_index_rank`

Rank of F0200

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `valuation_index_score`

Score of F0200

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `valuation_momentum`

Valuation momentum

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 33
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `valuation_momentum_rank`

Rank of F0210

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `valuation_momentum_score`

Score of F0210

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 44
- Alphas generated: 66
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `weekly_consensus_estimate_change_2`

Research institution name (short)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `weekly_consensus_estimate_change_3`

Research institution name (short)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `weekly_revenue_change_rank`

Rank of F0060

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `weekly_revenue_change_score`

Score of F0060

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `weekly_revenue_estimate_change_2`

Default display time (n days later)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `weekly_revenue_estimate_change_3`

Default display time (n days later)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `weighted_average_estimate`

Weighted average of estimates (Tianyan weighted consensus)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `weighted_average_estimate_recent`

3-month window weighted average after dropping outdated data, weighted by analyst accuracy, institution influence, and recency

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `weighted_mean_company_data_no_supplement`

Weighted average of forecasts for variant 4 using only company-reported data; supplemental entries excluded

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `weighted_mean_estimate_all_entries`

Weighted mean estimate including supplementary entries

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7943 (79.43%)
- Value score: Not reported
- Underutilized: yes

### `year_after_next_net_income_growth_rank`

Rank of F0190

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `year_after_next_net_income_growth_rate`

EBIT divided by revenue (EBIT margin)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

### `year_after_next_net_income_growth_score`

Normalized score (0–100) for F0190 (higher is better)

- Field type: `VECTOR`
- Dataset: `model14` (Quant Model Data)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "model30"
dataset_name: "EPS Estimate Model"
category: "Model"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 48
generated_at: "2026-07-23T16:53:23+08:00"
---

# EPS Estimate Model (`model30`) data fields

**Category:** Model

This dataset provides detailed metrics on analyst earnings estimate revisions, including proprietary weighted forecasts, predicted surprises, and consensus estimates. It captures the frequency, direction, and magnitude of analyst revisions, as well as the accuracy of individual analysts. By tracking changes in earnings expectations and identifying clusters of fresh versus stale revisions, the dataset offers valuable insights into market sentiment and potential price movements. Investors and quantitative researchers can leverage these signals to anticipate earnings surprises and identify stocks likely to outperform or underperform, making it a powerful tool for forecasting short-term and medium-term price trends.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 48
- Users: 736
- Alphas generated: 7,281
- Coverage: 0.8985 (89.85%)
- Value score: 2

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `is_parent_company_flag`

Indicator whether the entity is a parent company (1 = parent, 0 = otherwise)

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9562 (95.62%)
- Value score: Not reported

### `mdl30_numnly_fq1_eps`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Quarter 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 156
- Alphas generated: 940
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `mdl30_numnly_fq2_eps`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Quarter 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 110
- Alphas generated: 704
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `mdl30_numnly_fy1_eps`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 142
- Alphas generated: 873
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `mdl30_numnly_fy2_eps`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Year 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 122
- Alphas generated: 594
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `mdl30_psprise_pct_f12m_eps`

Predicted percent surprise in EPS for forward 12 months (SmartEstimate versus consensus mean)

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 106
- Alphas generated: 629
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `mdl30_psprise_pct_fq1_eps`

Predicted percent surprise in EPS for Fiscal Quarter 1 (SmartEstimate versus consensus mean)

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 105
- Alphas generated: 559
- Coverage: 0.9278 (92.78%)
- Value score: Not reported

### `mdl30_psprise_pct_fq2_eps`

Predicted percent surprise in EPS for Fiscal Quarter 2 (SmartEstimate versus consensus mean)

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 87
- Alphas generated: 754
- Coverage: 0.9245 (92.45%)
- Value score: Not reported

### `mdl30_psprise_pct_fy1_eps`

Predicted percent surprise in EPS for Fiscal Year 1 (SmartEstimate versus consensus mean)

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 102
- Alphas generated: 611
- Coverage: 0.95 (95.00%)
- Value score: Not reported

### `mdl30_psprise_pct_fy2_eps`

Predicted percent surprise in EPS for Fiscal Year 2 (SmartEstimate versus consensus mean)

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 95
- Alphas generated: 540
- Coverage: 0.9485 (94.85%)
- Value score: Not reported

### `mdl30_smartestimate_f12m_eps`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Forward 12 Months

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 104
- Alphas generated: 618
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `mdl30_smartestimate_fq1_eps`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Quarter 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 160
- Alphas generated: 912
- Coverage: 0.9278 (92.78%)
- Value score: Not reported

### `mdl30_smartestimate_fq2_eps`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Quarter 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 112
- Alphas generated: 768
- Coverage: 0.9245 (92.45%)
- Value score: Not reported

### `mdl30_smartestimate_fy1_eps`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 96
- Alphas generated: 605
- Coverage: 0.95 (95.00%)
- Value score: Not reported

### `mdl30_smartestimate_fy2_eps`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Year 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 101
- Alphas generated: 666
- Coverage: 0.9485 (94.85%)
- Value score: Not reported

### `parent_company_indicator`

Indicator if the entity is a parent company (1 parent, 0 otherwise)

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9562 (95.62%)
- Value score: Not reported

### `period_end_fq1_date`

End date for the first projected fiscal quarter.

- Field type: `SYMBOL`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.954 (95.40%)
- Value score: Not reported

### `period_end_fq2_date`

End date for the second projected fiscal quarter.

- Field type: `SYMBOL`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9539 (95.39%)
- Value score: Not reported

### `period_end_fy1_date`

End date for the first projected fiscal year.

- Field type: `SYMBOL`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9554 (95.54%)
- Value score: Not reported

### `period_end_fy2_date`

End date for the second projected fiscal year.

- Field type: `SYMBOL`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9553 (95.53%)
- Value score: Not reported

### `star_eps_analyst_number_fq1`

Number of SmartEstimate Analysts FQ1 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 9
- Alphas generated: 21
- Coverage: 0.7907 (79.07%)
- Value score: Not reported

### `star_eps_analyst_number_fq2`

Number of SmartEstimate Analysts FQ2 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 17
- Coverage: 0.789 (78.90%)
- Value score: Not reported

### `star_eps_analyst_number_fy1`

Number of SmartEstimate Analysts FY1 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 37
- Coverage: 0.8009 (80.09%)
- Value score: Not reported

### `star_eps_analyst_number_fy2`

Number of SmartEstimate Analysts FY2 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 21
- Coverage: 0.8001 (80.01%)
- Value score: Not reported

### `star_eps_smart_estimate_12m`

SmartEstimate F12M EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 25
- Coverage: 0.7816 (78.16%)
- Value score: Not reported

### `star_eps_smart_estimate_fq1`

SmartEstimate FQ1 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 45
- Coverage: 0.7567 (75.67%)
- Value score: Not reported

### `star_eps_smart_estimate_fq2`

SmartEstimate FQ2 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 28
- Coverage: 0.7525 (75.25%)
- Value score: Not reported

### `star_eps_smart_estimate_fy1`

SmartEstimate FY1 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 18
- Coverage: 0.7852 (78.52%)
- Value score: Not reported

### `star_eps_smart_estimate_fy2`

SmartEstimate FY2 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 7
- Alphas generated: 23
- Coverage: 0.7836 (78.36%)
- Value score: Not reported

### `star_eps_surprise_prediction_12m`

Predicted Surprise % F12M EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 21
- Coverage: 0.7924 (79.24%)
- Value score: Not reported

### `star_eps_surprise_prediction_fq1`

Predicted Surprise % FQ1 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 20
- Coverage: 0.7679 (76.79%)
- Value score: Not reported

### `star_eps_surprise_prediction_fq2`

Predicted Surprise % FQ2 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 10
- Coverage: 0.7635 (76.35%)
- Value score: Not reported

### `star_eps_surprise_prediction_fy1`

Predicted Surprise % FY1 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 14
- Coverage: 0.7961 (79.61%)
- Value score: Not reported

### `star_eps_surprise_prediction_fy2`

Predicted Surprise % FY2 EPS

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 17
- Coverage: 0.7945 (79.45%)
- Value score: Not reported

### `star_new_eps_analyst_number_fq1`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Quarter 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 144
- Alphas generated: 524
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `star_new_eps_analyst_number_fq2`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Quarter 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 109
- Alphas generated: 570
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `star_new_eps_analyst_number_fy1`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 142
- Alphas generated: 623
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `star_new_eps_analyst_number_fy2`

Number of analysts included in the StarMine SmartEstimate for EPS for Fiscal Year 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 113
- Alphas generated: 590
- Coverage: 0.9561 (95.61%)
- Value score: Not reported

### `star_new_eps_smart_estimate_12m`

StarMine SmartEstimate (analyst-weighted) EPS forecast for the forward 12 months

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 145
- Alphas generated: 772
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `star_new_eps_smart_estimate_fq1`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Quarter 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 195
- Alphas generated: 1,297
- Coverage: 0.9278 (92.78%)
- Value score: Not reported

### `star_new_eps_smart_estimate_fq2`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Quarter 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 122
- Alphas generated: 778
- Coverage: 0.9245 (92.45%)
- Value score: Not reported

### `star_new_eps_smart_estimate_fy1`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 124
- Alphas generated: 614
- Coverage: 0.95 (95.00%)
- Value score: Not reported

### `star_new_eps_smart_estimate_fy2`

StarMine SmartEstimate (analyst-weighted) EPS forecast for Fiscal Year 2

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 127
- Alphas generated: 774
- Coverage: 0.9485 (94.85%)
- Value score: Not reported

### `star_new_eps_surprise_prediction_12m`

Predicted surprise percentage for EPS over the forward 12 months, as the deviation of SmartEstimate from the consensus mean

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 106
- Alphas generated: 542
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `star_new_eps_surprise_prediction_fq1`

Predicted surprise percentage for EPS for Fiscal Quarter 1, as the deviation of SmartEstimate from the consensus mean

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 116
- Alphas generated: 678
- Coverage: 0.9278 (92.78%)
- Value score: Not reported

### `star_new_eps_surprise_prediction_fq2`

Predicted surprise percentage for EPS for Fiscal Quarter 2, as the deviation of SmartEstimate from the consensus mean

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 81
- Alphas generated: 397
- Coverage: 0.9245 (92.45%)
- Value score: Not reported

### `star_new_eps_surprise_prediction_fy1`

Predicted surprise percentage for EPS for Fiscal Year 1, as the deviation of SmartEstimate from the consensus mean

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 106
- Alphas generated: 584
- Coverage: 0.95 (95.00%)
- Value score: Not reported

### `star_new_eps_surprise_prediction_fy2`

Predicted surprise percentage for EPS for Fiscal Year 2, as the deviation of SmartEstimate from the consensus mean

- Field type: `MATRIX`
- Dataset: `model30` (EPS Estimate Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 111
- Alphas generated: 610
- Coverage: 0.9485 (94.85%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "predictive_starmine"
dataset_name: "Predictive Analyst-Company Signal Set"
category: "Model"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 1196
generated_at: "2026-07-23T17:19:47+08:00"
---

# Predictive Analyst-Company Signal Set (`predictive_starmine`) data fields

**Category:** Model

This dataset provides predictive signals specifically designed for advanced analyst and company relationship modeling, leveraging deep learning on company relations and analyst estimate data. It enhances traditional analyst revision and valuation models by integrating both company-to-company (Revere) and analyst-to-company (IBES) information, resulting in higher quality and broader coverage signals, especially for global equities. The dataset includes modules that generate forward-looking signals based on changes in analyst sentiment, earnings revisions, and valuation metrics, all informed by the underlying network of business relationships. These predictive signals can be used to anticipate future price movements by capturing both direct analyst actions and the economic linkages between companies, offering a unique edge for quantitative price prediction and alpha generation.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 1,196
- Users: 29
- Alphas generated: 60
- Coverage: 0.9764 (97.64%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `actual_ebitda_last_quarter`

Actual reported EBITDA for the most recent fiscal quarter.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9041 (90.41%)
- Value score: Not reported

### `actual_last_quarter_earnings`

Actual earnings for the most recent quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `actual_last_quarter_earnings_2`

Actual earnings for the most recently reported quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `actual_last_quarter_earnings_3`

Actual earnings reported in the most recently reported quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9839 (98.39%)
- Value score: Not reported

### `actual_last_quarter_earnings_7`

Actual earnings reported in the most recently reported quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9839 (98.39%)
- Value score: Not reported

### `actual_last_quarter_ebitda`

Actual EBITDA reported for the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9041 (90.41%)
- Value score: Not reported

### `actual_last_quarter_ebitda_3`

Actual EBITDA reported for the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9273 (92.73%)
- Value score: Not reported

### `actual_last_quarter_ebitda_7`

Actual EBITDA reported for the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9273 (92.73%)
- Value score: Not reported

### `actual_last_quarter_revenue`

Actual revenue reported in the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `actual_last_quarter_revenue_2`

Actual revenue reported in the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `actual_last_quarter_revenue_3`

Actual revenue reported in the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9831 (98.31%)
- Value score: Not reported

### `actual_last_quarter_revenue_6`

Actual revenue reported in the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9831 (98.31%)
- Value score: Not reported

### `actual_last_year_earnings`

Actual earnings reported in the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `actual_last_year_earnings_2`

Actual earnings reported for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `actual_last_year_earnings_3`

Actual earnings reported for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.981 (98.10%)
- Value score: Not reported

### `actual_last_year_earnings_6`

Actual earnings reported for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.981 (98.10%)
- Value score: Not reported

### `actual_last_year_ebitda_2`

Actual EBITDA reported for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9328 (93.28%)
- Value score: Not reported

### `actual_last_year_ebitda_2a`

Actual EBITDA reported for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9285 (92.85%)
- Value score: Not reported

### `actual_last_year_ebitda_7`

Actual EBITDA reported for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9328 (93.28%)
- Value score: Not reported

### `actual_last_year_revenue`

Actual revenue reported in the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9954 (99.54%)
- Value score: Not reported

### `actual_last_year_revenue_2`

Actual revenue reported for the most recently completed fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9812 (98.12%)
- Value score: Not reported

### `actual_last_year_revenue_3`

Actual revenue reported in the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9954 (99.54%)
- Value score: Not reported

### `actual_last_year_revenue_4`

Actual revenue reported for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9812 (98.12%)
- Value score: Not reported

### `analyst_downgrade_count_14d`

Number of analyst downgrades aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_14d_2`

Number of analyst rating downgrades aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_14d_21`

Number of analyst downgrades in the past 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_14d_5`

Number of analyst downgrades over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_30d_2`

Number of analyst downgrades over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_30d_3`

Number of analyst downgrades in the past 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_30d_4`

Number of analyst downgrades over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_30d_5`

Number of analyst recommendation downgrades over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_60d`

Number of analyst downgrades over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_60d_2`

Number of analyst downgrades over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_60d_3`

Number of analyst recommendation downgrades over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_60d_4`

Number of analyst recommendation downgrades over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_7d`

Number of analyst downgrades in the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_7d_3`

Number of analyst recommendation downgrades over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_7d_4`

Number of analyst recommendation downgrades over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_7d_7`

Number of analyst recommendation downgrades over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_90d`

Number of analyst downgrades over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downgrade_count_90d_3`

Number of analyst recommendation downgrades over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downgrade_count_90d_6`

Number of analyst recommendation downgrades over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_14d_2`

Number of analysts revising earnings estimates downward for fiscal quarter 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_14d_4`

Number of analysts who revised earnings estimates downward for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_14d_7`

Count of analysts who lowered FQ1 earnings estimates in the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_30d`

Number of analysts revising earnings estimates downward for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_30d_2`

Number of analysts revising downward their earnings estimates for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_30d_4`

Number of analysts revising down earnings estimates for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_30d_7`

Number of analysts who lowered FQ1 earnings estimates over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_7d`

Number of analysts who revised their fiscal quarter 1 earnings estimates downward over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_7d_3`

Number of analysts who lowered their fiscal quarter 1 earnings estimates over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_7d_5`

Number of analysts who revised earnings estimates downward for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_earnings_7d_6`

Number of analysts revising earnings estimates downward for fiscal quarter 1 (FQ1) over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_14d_2`

Number of analysts revising EBITDA estimates downward for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_14d_3`

Number of analysts who lowered their fiscal quarter 1 EBITDA estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_14d_4`

Number of analysts who revised their FQ1 EBITDA estimates downward over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_14d_7`

Number of analysts who lowered their EBITDA estimates for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_30d`

Number of analysts who revised EBITDA estimates downward for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_30d_4`

Number of analysts revising downward their EBITDA estimates for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_30d_5`

Number of analysts revising EBITDA estimates downward for fiscal quarter 1 (FQ1) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_7d`

Number of analysts revising EBITDA estimates down for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_7d_7`

Number of analysts revising down EBITDA estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_ebitda_7d_8`

Number of analysts revising down their EBITDA estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_14d`

Number of analysts revising revenue estimates downward for fiscal quarter 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_14d_2`

Number of analysts revising revenue estimates downward for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_14d_4`

Number of analysts revising downward their revenue estimates for fiscal quarter 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_14d_5`

Number of analysts revising downward their revenue estimates for fiscal quarter 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_30d_2`

Number of analysts revising revenue estimates downward for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_30d_3`

Number of analysts revising revenue estimates downward for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_30d_4`

Number of analysts revising downward their revenue estimates for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_30d_7`

Number of analysts revising down their revenue estimates for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_7d_3`

Number of analysts who revised revenue estimates downward for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_7d_5`

Number of analysts revising downward their revenue estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq1_revenue_7d_6`

Number of analysts revising down their revenue estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_14d`

Number of analysts revising earnings estimates down for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_14d_3`

Number of analysts who revised their earnings estimates downward for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_14d_4`

Number of analysts revising downward their earnings estimates for Fiscal Quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_14d_6`

Number of analysts who revised their fiscal quarter 2 earnings estimates downward over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_30d_2`

Number of analysts revising downward their earnings estimates for fiscal quarter 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_30d_3`

Number of analysts revising downward their earnings estimates for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_30d_31`

Number of analysts revising their earnings estimates downward for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_30d_5`

Number of analysts who lowered their earnings estimates for fiscal quarter 2 (FQ2) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_7d_2`

Number of analysts revising earnings estimates down for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_7d_7`

Number of analysts who lowered their earnings estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_earnings_7d_8`

Number of analysts revising earnings estimates downward for fiscal quarter 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_14d`

Number of analysts who revised down EBITDA estimates for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_14d_2`

Number of analysts who revised down their EBITDA estimates for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_14d_7`

Number of analysts revising down their EBITDA estimates for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_14d_8`

Number of analysts who revised EBITDA estimates downward for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_30d_3`

Number of analysts revising their EBITDA estimates downward for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_30d_5`

Number of analysts revising down EBITDA estimates for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_7d`

Number of analysts who revised their fiscal quarter 2 EBITDA estimates downward over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_7d_2`

Number of analysts who revised down their EBITDA estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_ebitda_7d_7`

Number of analysts revising down their EBITDA estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_14d_2`

Number of analysts who lowered their revenue estimate for fiscal quarter 2 in the past 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_14d_3`

Number of analysts lowering their revenue estimates for fiscal quarter 2 (FQ2) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_14d_4`

Number of analysts who lowered their FQ2 revenue estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_14d_6`

Number of analysts who lowered their revenue estimates for fiscal quarter 2 (FQ2) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_30d_2`

Number of analysts revising revenue estimates downward for fiscal quarter 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_30d_3`

Number of analysts revising downward their revenue estimates for fiscal quarter 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_30d_6`

Number of analysts who lowered their revenue estimates for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_7d_2`

Number of analysts revising down revenue estimates for fiscal quarter 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_7d_7`

Number of analysts revising down their revenue estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fq2_revenue_7d_8`

Number of analysts who revised down their revenue estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_7d`

Number of analysts revising earnings estimates down for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_14d`

Number of analysts revising earnings estimates down for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_14d_4`

Number of analysts who lowered their FY1 earnings estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_14d_6`

Number of analysts who lowered their earnings estimates for fiscal year 1 (FY1) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_30d`

Number of analysts revising earnings estimates down for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_30d_4`

Number of analysts revising earnings estimates downward for fiscal year 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_30d_7`

Number of analysts revising down their earnings estimates for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_7d_3`

Number of analysts who revised down their earnings estimates for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_7d_5`

Number of analysts revising down earnings estimates for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_earnings_7d_7`

Number of analysts who lowered their earnings estimates for fiscal year 1 (FY1) over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_14d`

Number of analysts revising EBITDA estimates down for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_14d_3`

Number of analysts who lowered their FY1 EBITDA estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_14d_6`

Number of analysts revising down their EBITDA estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_30d_2`

Number of analysts revising EBITDA estimates down for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_30d_3`

Number of analysts who revised EBITDA estimates downward for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_30d_5`

Number of analysts revising EBITDA estimates downward for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_7d_2`

Number of analysts who lowered their EBITDA estimate for fiscal year 1 in the past 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_7d_4`

Number of analysts revising down EBITDA estimates for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_ebitda_7d_5`

Number of analysts revising down their EBITDA estimates for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_14d_2`

Number of analysts who revised down fiscal year 1 revenue estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_14d_3`

Number of analysts revising revenue estimates downward for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_14d_4`

Number of analysts who revised their fiscal year 1 revenue estimates downward over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_14d_7`

Number of analysts revising down revenue estimates for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_30d_2`

Number of analysts revising revenue estimates downward for fiscal year 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_30d_4`

Number of analysts revising down revenue estimates for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_30d_5`

Number of analysts revising down revenue estimates for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_7d`

Number of analysts revising revenue estimates downward for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_7d_3`

Number of analysts who lowered their fiscal year 1 revenue estimates over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_7d_5`

Number of analysts who lowered their FY1 revenue estimates over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_downward_revision_count_fy1_revenue_7d_7`

Number of analysts who lowered their revenue estimates for fiscal year 1 (FY1) over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_revisions_score_2`

Overall score from the Analyst Revisions Model (ARM)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `analyst_revisions_score_21`

Composite score indicating analyst revisions activity (ARM)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `analyst_revisions_score_21_2`

Composite score reflecting analyst revisions activity

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `analyst_revisions_score_7`

Composite score reflecting analyst revisions activity

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `analyst_upgrade_count_14d`

Number of analyst upgrades over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_14d_2`

Number of analyst rating upgrades over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_14d_3`

Number of analyst upgrades over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_14d_5`

Number of analyst upgrades over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_30d_2`

Number of analyst upgrades over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_30d_21`

Number of analyst upgrades aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_30d_4`

Number of analyst recommendation upgrades over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_30d_6`

Number of analyst upgrades over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_60d`

Number of analyst upgrades over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_60d_2`

Number of analyst recommendation upgrades over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_60d_5`

Number of analyst upgrades over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_7d_2`

Number of analyst upgrades over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9742 (97.42%)
- Value score: Not reported

### `analyst_upgrade_count_7d_3`

Number of analyst upgrades over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_7d_4`

Number of analyst recommendation upgrades over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_7d_7`

Number of analyst recommendation upgrades over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_90d_2`

Number of analyst recommendation upgrades over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_90d_3`

Number of analyst upgrades over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upgrade_count_90d_31`

Number of analyst upgrades in the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upgrade_count_90d_7`

Number of analyst recommendation upgrades over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_14d_2`

Number of analysts revising earnings estimates up for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_14d_4`

Number of analysts who revised earnings estimates upward for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_14d_5`

Number of analysts who raised their FQ1 earnings estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_14d_6`

Number of analysts revising earnings estimates upward for fiscal quarter 1 (FQ1) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_30d`

Number of analysts who revised their fiscal quarter 1 earnings estimates upward over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_30d_3`

Number of analysts who revised their fiscal quarter 1 earnings estimates upward over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_30d_5`

Number of analysts who revised their earnings estimates upward for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_30d_7`

Number of analysts revising earnings estimates upward for fiscal quarter 1 (FQ1) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_7d_2`

Number of analysts who raised their earnings estimate for fiscal quarter 1 in the past 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_7d_3`

Number of analysts revising up earnings estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_7d_7`

Count of analysts who raised FQ1 earnings estimates in the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_earnings_7d_8`

Number of analysts who raised their FQ1 earnings estimates over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_14d_2`

Number of analysts who raised their EBITDA estimate for fiscal quarter 1 in the past 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_14d_4`

Number of analysts revising EBITDA estimates upward for fiscal quarter 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_14d_6`

Number of analysts who raised their EBITDA estimates for fiscal quarter 1 (FQ1) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_30d`

Number of analysts who raised their FQ1 EBITDA estimates over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_30d_2`

Number of analysts revising EBITDA estimates upward for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_30d_6`

Number of analysts revising up EBITDA estimates for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_7d`

Number of analysts revising EBITDA estimates upward for fiscal quarter 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_7d_2`

Number of analysts who revised EBITDA estimates upward for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_7d_7`

Number of analysts who raised FQ1 EBITDA estimates over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_ebitda_7d_8`

Number of analysts revising up EBITDA estimate for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_14d`

Number of analysts revising revenue estimates up for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_14d_5`

Number of analysts revising revenue estimates upward for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_14d_6`

Number of analysts who raised their revenue estimates for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_30d`

Number of analysts revising up revenue estimates for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_30d_2`

Number of analysts revising revenue estimates up for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_30d_6`

Number of analysts revising revenue estimates upward for fiscal quarter 1 (FQ1) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_7d_2`

Number of analysts revising revenue estimates up for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_7d_5`

Number of analysts revising up revenue estimate for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq1_revenue_7d_6`

Number of analysts who raised their revenue estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_14d_2`

Number of analysts revising up their earnings forecast for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_14d_3`

Number of analysts who raised their FQ2 earnings estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_14d_7`

Number of analysts revising earnings estimates upward for fiscal quarter 2 (FQ2) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_30d_4`

Number of analysts who raised their FQ2 earnings estimates over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_30d_5`

Number of analysts who revised their fiscal quarter 2 earnings estimates upward over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_7d_2`

Number of analysts who revised their earnings estimates upward for fiscal quarter 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_7d_21`

Number of analysts revising earnings estimates up for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_7d_7`

Number of analysts who raised their earnings estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_earnings_7d_8`

Number of analysts revising up earnings estimate for fiscal quarter 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_14d`

Number of analysts revising up their forecast for EBITDA for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_14d_3`

Number of analysts revising up EBITDA estimates for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_14d_7`

Number of analysts revising up their EBITDA estimate for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_14d_8`

Number of analysts revising up EBITDA estimates for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_30d`

Number of analysts who revised their fiscal quarter 2 EBITDA estimates upward over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_30d_4`

Number of analysts revising up EBITDA estimates for fiscal quarter 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_30d_6`

Number of analysts who increased their EBITDA estimates for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_7d_2`

Number of analysts revising EBITDA estimates upward for fiscal quarter 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_7d_7`

Number of analysts who revised their fiscal quarter 2 EBITDA estimates upward over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_ebitda_7d_8`

Number of analysts who raised their FQ2 EBITDA estimates over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_14d`

Number of analysts revising revenue estimates upwards for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_14d_3`

Number of analysts revising revenue estimates upward for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_14d_5`

Number of analysts revising revenue estimates upward for fiscal quarter 2 (FQ2) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_30d_2`

Number of analysts revising up their revenue forecast for fiscal quarter 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_30d_3`

Number of analysts revising revenue estimates upward for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_30d_6`

Number of analysts who raised their revenue estimates for fiscal quarter 2 (FQ2) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_7d`

Number of analysts revising revenue estimates upward for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_7d_4`

Number of analysts who revised their fiscal quarter 2 revenue estimates upward over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_7d_7`

Number of analysts revising revenue estimates upward for fiscal quarter 2 (FQ2) over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fq2_revenue_7d_8`

Number of analysts revising upward their revenue estimates for fiscal quarter 2 within the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_7d`

Number of analysts revising up their earnings forecast for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_14d_2`

Number of analysts revising earnings estimates upward for fiscal year 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_14d_3`

Number of analysts who raised their fiscal year 1 earnings estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_14d_4`

Number of analysts revising earnings estimates upwards for Fiscal Year 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_14d_7`

Number of analysts revising earnings estimates upward for fiscal year 1 (FY1) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_30d_2`

Number of analysts revising earnings estimates upward for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_30d_3`

Number of analysts revising earnings estimates upward for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_30d_5`

Number of analysts who raised their FY1 earnings estimates over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_30d_6`

Number of analysts revising earnings estimates upward for fiscal year 1 (FY1) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_7d`

Number of analysts revising up earnings estimates for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_7d_3`

Number of analysts revising up earnings estimates for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_earnings_7d_7`

Number of analysts who increased their earnings estimates for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_14d_2`

Number of analysts who revised their fiscal year 1 EBITDA estimates upward over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_14d_4`

Number of analysts revising up EBITDA estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_14d_5`

Number of analysts revising EBITDA estimates upward for fiscal year 1 (FY1) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_30d`

Number of analysts revising up EBITDA estimate for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_30d_2`

Number of analysts revising EBITDA estimates upward for fiscal year 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_30d_3`

Number of analysts who raised their EBITDA estimate for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_30d_6`

Number of analysts who raised their EBITDA estimates for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_7d`

Number of analysts revising up their EBITDA forecast for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_7d_3`

Number of analysts revising up EBITDA estimates for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_7d_4`

Number of analysts revising EBITDA estimates upward for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_ebitda_7d_6`

Number of analysts who raised their EBITDA estimates for fiscal year 1 (FY1) over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_14d_2`

Number of analysts revising revenue estimates upward for fiscal year 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_14d_3`

Number of analysts who revised up revenue estimates for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_14d_4`

Number of analysts who raised their FY1 revenue estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_14d_7`

Number of analysts who increased their revenue estimates for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_30d_2`

Number of analysts revising revenue estimates upward for fiscal year 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_30d_4`

Number of analysts revising revenue estimates upward for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_30d_6`

Number of analysts revising up their revenue estimates for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_7d_2`

Number of analysts revising revenue estimates upward for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_7d_3`

Number of analysts revising revenue estimates upward for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_7d_4`

Number of analysts revising revenue estimates upwards for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy1_revenue_7d_6`

Number of analysts revising up their revenue estimates for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_14d`

Number of analysts revising earnings estimates upward for fiscal year 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_14d_3`

Number of analysts who revised earnings estimates upward for fiscal year 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_14d_5`

Number of analysts who revised earnings estimates upward for fiscal year 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_14d_7`

Number of analysts who revised earnings estimates upward for fiscal year 2 (FY2) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_30d_2`

Number of analysts revising up their earnings forecast for fiscal year 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_30d_3`

Number of analysts who revised earnings estimates upward for fiscal year 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_30d_4`

Number of analysts who revised their earnings estimates upward for fiscal year 2 (FY2) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_30d_6`

Number of analysts revising up their earnings estimates for fiscal year 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_7d`

Number of analysts who revised their fiscal year 2 earnings estimates upward over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_7d_4`

Number of analysts revising earnings estimates upward for fiscal year 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_7d_41`

Number of analysts who raised their fiscal year 2 earnings estimates over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_earnings_7d_5`

Number of analysts revising up their earnings estimates for fiscal year 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_14d`

Number of analysts revising EBITDA estimates up for fiscal year 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_14d_3`

Number of analysts revising EBITDA estimates upward for fiscal year 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_14d_4`

Number of analysts revising EBITDA estimates upward for fiscal year 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_14d_6`

Number of analysts revising EBITDA estimates upward for fiscal year 2 (FY2) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_30d_2`

Number of analysts revising up their EBITDA forecast for fiscal year 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_30d_3`

Number of analysts who revised their fiscal year 2 EBITDA estimates upward over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_30d_4`

Number of analysts who revised their EBITDA estimates upward for fiscal year 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_30d_7`

Number of analysts who raised their EBITDA estimates for fiscal year 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_7d_2`

Number of analysts who raised their EBITDA estimate for fiscal year 2 in the past 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_7d_4`

Number of analysts revising EBITDA estimates upward for fiscal year 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_ebitda_7d_5`

Number of analysts revising up EBITDA estimates for fiscal year 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_14d`

Number of analysts who raised their FY2 revenue estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_14d_7`

Number of analysts revising up revenue estimates for fiscal year 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_14da`

Number of analysts revising up their revenue forecast for fiscal year 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_30d`

Number of analysts revising up revenue estimates for fiscal year 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_30d_2`

Number of analysts revising up their revenue forecast for fiscal year 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_30d_3`

Number of analysts revising revenue estimates upward for fiscal year 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_30d_6`

Number of analysts who increased their revenue estimates for fiscal year 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_7d_2`

Number of analysts who raised their revenue estimate for fiscal year 2 in the past 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_7d_3`

Number of analysts who revised their fiscal year 2 revenue estimates upward over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_7d_4`

Number of analysts revising revenue estimates upwards for fiscal year 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `analyst_upward_revision_count_fy2_revenue_7d_5`

Number of analysts revising up their revenue estimates for fiscal year 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `arm_country_rank_score_2`

Analyst Revisions Model rank at the country level expressed as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_country_rank_score_3`

Analyst Revisions Model country rank represented as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_country_rank_score_31`

Country-level percentile rank of the ARM score expressed as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_country_rank_score_7`

Analyst Revisions Model rank at the country level represented as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_global_rank_score`

Analyst Revisions Model global percentile rank expressed as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_global_rank_score_2`

Analyst Revisions Model global rank expressed as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_global_rank_score_3`

Analyst Revisions Model global rank as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_global_rank_score_31`

Global percentile rank of the ARM score expressed as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_new_activity_flag`

Flag indicating new activity in the Analyst Revisions Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `arm_new_activity_flag_2`

Flag indicating new activity detected by the Analyst Revisions Model (ARM)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `arm_new_activity_flag_21`

Flag indicating new analyst revisions activity

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `arm_new_activity_flag_6`

Flag indicating new activity detected by the Analyst Revisions Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `arm_preferred_earnings_component_score`

Preferred earnings revisions component score in the Analyst Revisions Model, expressed as a floating point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_preferred_earnings_component_score_2`

Floating point value representing the preferred earnings component from the Analyst Revisions Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_preferred_earnings_component_score_6`

Preferred earnings component of the Analyst Revisions Model expressed as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_recommendation_component_score`

Score reflecting the impact of analyst recommendation changes in the ARM model.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `arm_recommendations_component_score`

Floating-point component score of the Analyst Revisions Model representing analyst recommendations

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `arm_recommendations_component_score_3`

Floating-point component score for analyst recommendations within the Analyst Revisions Model (ARM)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `arm_recommendations_component_score_6`

Floating-point score for the analyst recommendations component within the Analyst Revisions Model (ARM)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `arm_region_rank_decimal`

Decimal rank value representing the region in the Analyst Revisions Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_region_rank_decimal_2`

Decimal regional rank in the Analyst Revisions Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_region_rank_decimal_21`

Regional percentile rank of the ARM score expressed as a decimal

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_region_rank_decimal_6`

Analyst Revisions Model regional rank expressed as a decimal

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_revenue_component_score`

Analyst Revisions Model revenue component (floating point)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `arm_revenue_component_score_3`

Revenue component of the Analyst Revisions Model expressed as a float

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `arm_revenue_component_score_4`

Analyst Revisions Model (ARM) revenue component score represented as a floating-point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `arm_score_5pt_scale`

Analyst Revisions Model (ARM) score representing 5-day change

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_score_5pt_scale_2`

Analyst Revisions Model (ARM) score representing 5-day change

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_score_5pt_scale_21`

Analyst Revisions Model score representing 5-day change

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `arm_score_5pt_scale_7`

Analyst Revisions Model five-day change score

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_score_change_1d`

Change in the Analyst Revisions Model (ARM) score over the last 1 day

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `arm_score_change_1d_2`

Change in Analyst Revisions Model (ARM) score over the last 1 day

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_score_change_1d_21`

Change in Analyst Revisions Model score over the last 1 day

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `arm_score_change_1d_3`

Change in Analyst Revisions Model score over the last 1 day

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_score_change_30d`

Change in Analyst Revisions Model (ARM) score over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `arm_score_change_30d_3`

Change in the Analyst Revisions Model score over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported

### `arm_score_change_30d_4`

Change in the Analyst Revisions Model (ARM) score over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9871 (98.71%)
- Value score: Not reported

### `arm_score_change_30d_6`

Change in Analyst Revisions Model score over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9871 (98.71%)
- Value score: Not reported

### `arm_score_change_3d`

Change in Analyst Revisions Model (ARM) score over the last 3 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9982 (99.82%)
- Value score: Not reported

### `arm_score_change_3d_2`

Change in the Analyst Revisions Model (ARM) score over the last 3 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_score_change_3d_21`

Change in Analyst Revisions Model (ARM) score over the last 3 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `arm_score_change_60d_2`

Change in Analyst Revisions Model (ARM) score over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9966 (99.66%)
- Value score: Not reported

### `arm_score_change_60d_3`

Change in Analyst Revisions Model score over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9866 (98.66%)
- Value score: Not reported

### `arm_score_change_60d_31`

Change in the Analyst Revisions Model (ARM) score over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9966 (99.66%)
- Value score: Not reported

### `arm_score_change_60d_7`

Change in the Analyst Revisions Model (ARM) score over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9866 (98.66%)
- Value score: Not reported

### `arm_score_change_7d_2`

Change in Analyst Revisions Model score over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9978 (99.78%)
- Value score: Not reported

### `arm_score_change_7d_3`

Change in Analyst Revisions Model (ARM) score over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9875 (98.75%)
- Value score: Not reported

### `arm_score_change_7d_6`

Change in the Analyst Revisions Model (ARM) score over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9875 (98.75%)
- Value score: Not reported

### `arm_score_change_90d`

Change in the Analyst Revisions Model score over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `arm_score_change_90d_2`

Change in Analyst Revisions Model score over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9965 (99.65%)
- Value score: Not reported

### `arm_score_change_90d_3`

Change in the Analyst Revisions Model (ARM) score over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9859 (98.59%)
- Value score: Not reported

### `arm_score_change_90d_4`

Change in Analyst Revisions Model score over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9859 (98.59%)
- Value score: Not reported

### `arm_secondary_earnings_component_score`

Float value representing the secondary earnings component in the Analyst Revisions Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9433 (94.33%)
- Value score: Not reported

### `arm_secondary_earnings_component_score_2`

Secondary earnings component score in the Analyst Revisions Model, expressed as a floating point value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9433 (94.33%)
- Value score: Not reported

### `arm_secondary_earnings_component_score_3`

Secondary earnings component in the Analyst Revisions Model (floating point value)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9484 (94.84%)
- Value score: Not reported

### `arm_secondary_earnings_component_score_7`

Secondary earnings component value in the Analyst Revisions Model (float)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9484 (94.84%)
- Value score: Not reported

### `cagr_base_year_projection`

Base year used for the CAGR calculations in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.966 (96.60%)
- Value score: Not reported

### `change_mean_recommendation_14d`

Change in the mean analyst recommendation over the past 14 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9989 (99.89%)
- Value score: Not reported

### `change_mean_recommendation_60d`

Change in the mean analyst recommendation over the past 60 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9974 (99.74%)
- Value score: Not reported

### `days_since_last_report_2`

Number of days passed since the last earnings or financial report

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `days_since_last_report_3`

Number of days since the last analyst report

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `days_since_last_report_7`

Number of days since the last report was issued

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9882 (98.82%)
- Value score: Not reported

### `ep_yield_pct_smest_f12m`

Earnings yield percentage based on SmartEstimate for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9867 (98.67%)
- Value score: Not reported

### `ep_yield_pct_smest_f12m_2`

Earnings yield percentage based on the SmartEstimate for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9977 (99.77%)
- Value score: Not reported

### `ep_yield_pct_smest_f12m_3`

Earnings yield percentage based on the SmartEstimate for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9977 (99.77%)
- Value score: Not reported

### `ep_yield_pct_smest_f12m_6`

Earnings yield percentage based on SmartEstimate for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9867 (98.67%)
- Value score: Not reported

### `ep_yield_pct_smest_fy1_2`

Earnings yield percentage based on SmartEstimate for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9976 (99.76%)
- Value score: Not reported

### `ep_yield_pct_smest_fy1_3`

Earnings yield percentage based on the SmartEstimate for FY1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9866 (98.66%)
- Value score: Not reported

### `ep_yield_pct_smest_fy1_6`

Earnings yield percentage based on SmartEstimate for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9866 (98.66%)
- Value score: Not reported

### `ep_yield_pct_smest_fy2`

Earnings yield percentage based on SmartEstimate for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9974 (99.74%)
- Value score: Not reported

### `ep_yield_pct_smest_fy2_2`

Earnings yield percentage based on the SmartEstimate for fiscal year 2 (year after next)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9974 (99.74%)
- Value score: Not reported

### `ep_yield_pct_smest_fy2_3`

Earnings yield percentage based on SmartEstimate for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `ep_yield_pct_smest_fy2_7`

Earnings yield percentage based on SmartEstimate for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `eq_vr_dlra1_new_accruals_component`

Percentile score reflecting the proportion of non-cash items in reported earnings, used to assess earnings quality.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9952 (99.52%)
- Value score: Not reported

### `eq_vr_dlra1_new_cashflow_component`

Percentile score evaluating the strength and sustainability of a company's cash flow relative to peers.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9809 (98.09%)
- Value score: Not reported

### `eq_vr_dlra1_new_exclusions_change`

Change in the exclusions component score compared to the previous period.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9926 (99.26%)
- Value score: Not reported

### `eq_vr_dlra1_new_exclusions_component`

Percentile score measuring the impact of excluded or nonrecurring items on reported earnings.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9951 (99.51%)
- Value score: Not reported

### `eq_vr_dlra1_new_industry_diff`

Difference between the company's composite score and the industry-region median.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `eq_vr_dlra1_new_industry_median`

Median value of the composite score within the company's industry and region.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `eq_vr_dlra1_new_operating_efficiency`

Percentile score measuring the efficiency of a company's operations in generating earnings from assets.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9941 (99.41%)
- Value score: Not reported

### `eq_vr_dlra1_new_operating_efficiency_change`

Change in the operating efficiency component score compared to the previous period.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9941 (99.41%)
- Value score: Not reported

### `eq_vr_dlra1_new_raw_score`

Unadjusted composite score for earnings quality and valuation before any normalization or beta adjustment.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9727 (97.27%)
- Value score: Not reported

### `eq_vr_dlra1_new_region_rank`

Percentile rank of the company within its geographic region based on the composite model score.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9816 (98.16%)
- Value score: Not reported

### `eq_vr_dlra1_new_score`

Composite score reflecting the overall ranking of a company based on earnings quality and valuation factors.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9739 (97.39%)
- Value score: Not reported

### `eq_vr_dlra1_new_sector_diff`

Difference between the company's composite score and the sector-region median.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9927 (99.27%)
- Value score: Not reported

### `eq_vr_dlra1_new_sector_median`

Median value of the earnings quality and valuation score within the company's sector and region.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `eq_vr_dlra2_new_v10`

Custom model output or component labeled as v10 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `eq_vr_dlra2_new_v11`

Custom model output or component labeled as v11 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9816 (98.16%)
- Value score: Not reported

### `eq_vr_dlra2_new_v12`

Custom model output or component labeled as v12 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9739 (97.39%)
- Value score: Not reported

### `eq_vr_dlra2_new_v13`

Custom model output or component labeled as v13 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9952 (99.52%)
- Value score: Not reported

### `eq_vr_dlra2_new_v14`

Custom model output or component labeled as v14 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9809 (98.09%)
- Value score: Not reported

### `eq_vr_dlra2_new_v15`

Custom model output or component labeled as v15 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9727 (97.27%)
- Value score: Not reported

### `eq_vr_dlra2_new_v16`

Custom model output or component labeled as v16 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9926 (99.26%)
- Value score: Not reported

### `eq_vr_dlra2_new_v17`

Custom model output or component labeled as v17 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9951 (99.51%)
- Value score: Not reported

### `eq_vr_dlra2_new_v18`

Custom model output or component labeled as v18 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9941 (99.41%)
- Value score: Not reported

### `eq_vr_dlra2_new_v19`

Custom model output or component labeled as v19 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9941 (99.41%)
- Value score: Not reported

### `eq_vr_dlra2_new_v5`

Custom model output or component labeled as v5 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `eq_vr_dlra2_new_v6`

Custom model output or component labeled as v6 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `eq_vr_dlra2_new_v7`

Custom model output or component labeled as v7 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `eq_vr_dlra2_new_v8`

Custom model output or component labeled as v8 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9927 (99.27%)
- Value score: Not reported

### `eq_vr_dlra2_new_v9`

Custom model output or component labeled as v9 from the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `eq_vr_dlra3_new_region_rank`

Percentile ranking of the combined earnings quality and valuation score relative to all companies in the same region.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9937 (99.37%)
- Value score: Not reported

### `eq_vr_dlra3_new_sector_diff`

Difference between a company's combined earnings quality and valuation score and the sector median in the region.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `eq_vr_dlra3_new_sector_median`

Median value of the earnings quality and valuation score within the sector for the current region.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9727 (97.27%)
- Value score: Not reported

### `eq_vr_dlra3_v10`

Custom model output or component labeled as v10 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `eq_vr_dlra3_v11`

Custom model output or component labeled as v11 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9816 (98.16%)
- Value score: Not reported

### `eq_vr_dlra3_v12`

Custom model output or component labeled as v12 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9739 (97.39%)
- Value score: Not reported

### `eq_vr_dlra3_v13`

Custom model output or component labeled as v13 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9952 (99.52%)
- Value score: Not reported

### `eq_vr_dlra3_v14`

Custom model output or component labeled as v14 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9809 (98.09%)
- Value score: Not reported

### `eq_vr_dlra3_v16`

Custom model output or component labeled as v16 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9926 (99.26%)
- Value score: Not reported

### `eq_vr_dlra3_v17`

Custom model output or component labeled as v17 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9951 (99.51%)
- Value score: Not reported

### `eq_vr_dlra3_v18`

Custom model output or component labeled as v18 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9941 (99.41%)
- Value score: Not reported

### `eq_vr_dlra3_v19`

Custom model output or component labeled as v19 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9941 (99.41%)
- Value score: Not reported

### `eq_vr_dlra3_v7`

Custom model output or component labeled as v7 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `eq_vr_dlra3_v8`

Custom model output or component labeled as v8 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9927 (99.27%)
- Value score: Not reported

### `eq_vr_dlra3_v9`

Custom model output or component labeled as v9 from the third version of the enhanced earnings quality and valuation module.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `forward_10yr_eps_cagr_projection`

Forward 10-year EPS compound annual growth rate from SmartGrowth

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.966 (96.60%)
- Value score: Not reported

### `forward_5yr_eps_cagr_projection`

Compound annual growth rate of EPS from current to year 5 projected by the SmartGrowth model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.966 (96.60%)
- Value score: Not reported

### `forward_pe_mean_f12m_2`

Mean forward price-to-earnings ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `forward_pe_mean_f12m_3`

Mean forward price-to-earnings ratio estimated for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `forward_pe_mean_f12m_4`

Forward price to earnings ratio based on mean estimates for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `forward_pe_mean_f12m_6`

Mean forward price-to-earnings ratio based on estimates for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9753 (97.53%)
- Value score: Not reported

### `forward_pe_mean_fy1_2`

Forward price-to-earnings ratio mean estimate for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9827 (98.27%)
- Value score: Not reported

### `forward_pe_mean_fy1_3`

Forward price-to-earnings ratio based on mean FY1 earnings estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9729 (97.29%)
- Value score: Not reported

### `forward_pe_mean_fy1_5`

Mean forward price-to-earnings ratio based on fiscal year 1 (FY1) estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9729 (97.29%)
- Value score: Not reported

### `forward_pe_mean_fy2`

Mean forward price-to-earnings ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `forward_pe_mean_fy2_3`

Mean forward price-to-earnings ratio estimate for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported

### `forward_pe_mean_fy2_7`

Forward price-to-earnings ratio using mean analyst estimates for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.976 (97.60%)
- Value score: Not reported

### `forward_pe_smest_f12m_2`

Forward price-to-earnings ratio based on SmartEstimate for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9851 (98.51%)
- Value score: Not reported

### `forward_pe_smest_f12m_4`

Forward price to earnings ratio based on SmartEstimate for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9751 (97.51%)
- Value score: Not reported

### `forward_pe_smest_f12m_6`

Forward price-to-earnings ratio based on SmartEstimate for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9751 (97.51%)
- Value score: Not reported

### `forward_pe_smest_fy1`

Forward price-to-earnings ratio based on SmartEstimate for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9828 (98.28%)
- Value score: Not reported

### `forward_pe_smest_fy1_2`

Forward price-to-earnings ratio based on SmartEstimate for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9828 (98.28%)
- Value score: Not reported

### `forward_pe_smest_fy1_3`

Forward price-to-earnings ratio based on the StarMine SmartEstimate for FY1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9725 (97.25%)
- Value score: Not reported

### `forward_pe_smest_fy1_5`

Forward price-to-earnings ratio based on SmartEstimate for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9725 (97.25%)
- Value score: Not reported

### `forward_pe_smest_fy2`

Forward price-to-earnings ratio based on SmartEstimate for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9757 (97.57%)
- Value score: Not reported

### `forward_pe_smest_fy2_2`

Forward price-to-earnings ratio based on SmartEstimate for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `forward_pe_smest_fy2_7`

Forward price-to-earnings ratio based on SmartEstimate for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9757 (97.57%)
- Value score: Not reported

### `intrinsic_valuation_discount_rate`

Discount rate used in the intrinsic valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `intrinsic_value_projection_currency`

Intrinsic value computed in the specified projection currency

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `intrinsic_value_projection_currency_2`

Intrinsic value calculated in the specified projection currency

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `intrinsic_value_projection_currency_3`

The intrinsic value calculated in a specified projection currency

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `intrinsic_value_projection_currency_4`

Intrinsic value calculated in the specified projection currency

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_cagr_base_year`

Compound annual growth rate of projected earnings from the base year in the intrinsic value model.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_cagr_base_year_3`

Base year used for CAGR calculations in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9433 (94.33%)
- Value score: Not reported

### `iv_discount_rate`

Discount rate used in the intrinsic value valuation calculations

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_discount_rate_2`

Discount rate used in the intrinsic valuation calculations

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_discount_rate_3`

Discount rate used in the valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_dividends_projection_fy1`

Projected dividends per share for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `iv_dividends_projection_fy10`

Fiscal year 10 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy10_2`

Dividends per share (DPS) projection for fiscal year 10

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy11`

Fiscal year 11 dividends per share (DPS) projection

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy11_2`

Dividends per share (DPS) projection for fiscal year 11

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy12`

Projected dividends per share for fiscal year 12

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy12_2`

Dividends per share (DPS) projection for fiscal year 12 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy13`

Projected dividends per share for fiscal year 13

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy13_2`

Fiscal year 13 dividends per share (DPS) projection

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy14`

Projected dividends per share for fiscal year 14

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy14_2`

Dividends per share (DPS) projection for fiscal year 14 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy15`

Fiscal year 15 dividends per share (DPS) projection

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy15_2`

Dividends per share (DPS) projection for fiscal year 15

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy1_2`

Dividends per share (DPS) projection for fiscal year 1 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `iv_dividends_projection_fy2`

Fiscal year 2 dividends per share (DPS) estimate

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy2_2`

Dividends per share (DPS) projection for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy3`

Projected dividends per share for fiscal year 3

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy3_2`

Dividends per share (DPS) projection for fiscal year 3 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy4`

Dividends per share (DPS) projection for fiscal year 4 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy4_2`

Fiscal year 4 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy5`

Dividends per share (DPS) projection for fiscal year 5 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy5_2`

Dividends per share (DPS) projection for fiscal year 5

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy6`

Fiscal year 6 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy6_2`

Dividends per share (DPS) projection for fiscal year 6

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy7`

Fiscal year 7 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy7_2`

Fiscal year 7 dividends per share (DPS) projection

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_dividends_projection_fy8`

Fiscal year 8 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy9`

Projected dividends per share for fiscal year 9

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_dividends_projection_fy9_2`

Fiscal year 9 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy1`

Adjusted earnings per share (EPS) projection for fiscal year 1 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy10`

Adjusted earnings projection for FY10

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy10_2`

Adjusted earnings projection for fiscal year 10 (FY10)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy11`

Adjusted earnings per share (EPS) projection for fiscal year 11 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy11_2`

Adjusted earnings per share (EPS) projection for fiscal year 11

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy12`

Fiscal year 12 EPS projection (adjusted)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy12_2`

Adjusted earnings per share (EPS) projection for fiscal year 12

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy13`

Fiscal year 13 EPS projection (adjusted)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy13_2`

Adjusted earnings per share (EPS) projection for fiscal year 13

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy14`

Adjusted earnings per share (EPS) projection for fiscal year 14 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy14_2`

Adjusted earnings per share (EPS) projection for fiscal year 14

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy15`

Adjusted earnings projection for fiscal year 15

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy1_2`

Adjusted earnings per share (EPS) projection for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy2`

Adjusted earnings per share (EPS) projection for fiscal year 2 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy2_2`

Adjusted earnings projection for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy3`

Adjusted earnings per share (EPS) projection for fiscal year 3 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy3_2`

Adjusted earnings per share (EPS) projection for fiscal year 3

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy4`

Adjusted earnings projection for fiscal year 4 (FY4)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy4_2`

Adjusted earnings per share (EPS) projection for fiscal year 4

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy5`

Adjusted earnings projection for FY5

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy5_2`

Adjusted earnings projection for fiscal year 5 (FY5)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy6`

Adjusted earnings projection for fiscal year 6

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy7`

Adjusted earnings projection for FY7

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy8`

Adjusted earnings projection for fiscal year 8 (FY8)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy8_2`

Adjusted earnings per share (EPS) projection for fiscal year 8

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_earnings_projection_fy9`

Adjusted earnings per share (EPS) projection for fiscal year 9 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_earnings_projection_fy9_2`

Adjusted earnings per share (EPS) projection for fiscal year 9

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_forward_10yr_eps_cagr`

Projected 10-year compound annual growth rate of EPS from the SmartGrowth model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_forward_10yr_eps_cagr_2`

Projected 10-year compound annual growth rate of EPS from the SmartGrowth model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `iv_forward_10yr_eps_cagr_3`

Projected 10-year forward EPS compound annual growth rate from the SmartGrowth model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9433 (94.33%)
- Value score: Not reported

### `iv_forward_5yr_eps_cagr`

Projected EPS compound annual growth rate from current to year 5 per SmartGrowth

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_forward_5yr_eps_cagr_2`

Projected 5-year compound annual growth rate of EPS from the SmartGrowth model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `iv_forward_5yr_eps_cagr_3`

Compound annual growth rate of EPS from current to Year 5 projected by SmartGrowth

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9433 (94.33%)
- Value score: Not reported

### `iv_market_implied_10yr_eps_cagr`

Market-implied 10-year EPS compound annual growth rate based on current price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9831 (98.31%)
- Value score: Not reported

### `iv_market_implied_10yr_eps_cagr_2`

Market-implied 10-year compound annual growth rate of EPS based on the current market price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9833 (98.33%)
- Value score: Not reported

### `iv_market_implied_10yr_eps_cagr_3`

Market-implied compound annual growth rate of EPS over 10 years based on current market price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9425 (94.25%)
- Value score: Not reported

### `iv_market_implied_10yr_eps_cagr_4`

Market-implied compound annual growth rate of EPS over 10 years based on current price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9655 (96.55%)
- Value score: Not reported

### `iv_market_implied_5yr_eps_cagr`

Five-year compound annual growth rate of earnings implied by the current market price in the intrinsic value model.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9833 (98.33%)
- Value score: Not reported

### `iv_market_implied_5yr_eps_cagr_2`

Market-implied 5-year EPS compound annual growth rate based on current price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9831 (98.31%)
- Value score: Not reported

### `iv_market_implied_5yr_eps_cagr_3`

Market-implied compound annual growth rate of EPS over 5 years based on current market price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9425 (94.25%)
- Value score: Not reported

### `iv_market_implied_5yr_eps_cagr_dlra_2`

Market-implied EPS compound annual growth rate over 5 years based on current price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9833 (98.33%)
- Value score: Not reported

### `iv_projected_dividends_fy10_3`

Fiscal year 10 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy11_3`

Fiscal year 11 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy12_3`

Fiscal year 12 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy13`

Fiscal year 13 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy13_2`

Dividends per share (DPS) projection for fiscal year 13

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_dividends_fy14`

Fiscal year 14 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy15_3`

Fiscal year 15 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy1_3`

Fiscal year 1 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9908 (99.08%)
- Value score: Not reported

### `iv_projected_dividends_fy2_3`

Projected dividends per share (DPS) for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy3_2`

Fiscal year 3 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy4_3`

Fiscal year 4 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy5_3`

Fiscal year 5 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy5_4`

Dividends per share (DPS) projection for fiscal year 5

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_dividends_fy6_3`

Fiscal year 6 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy7_2`

Fiscal year 7 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy8`

Fiscal year 8 dividends per share (DPS) projection

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_projected_dividends_fy8_3`

Fiscal year 8 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy8_4`

Dividends per share (DPS) projection for fiscal year 8

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_dividends_fy9_3`

Fiscal year 9 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_dividends_fy9_4`

Dividends per share (DPS) projection for fiscal year 9

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_earnings_fy10_3`

Adjusted earnings projection for FY10

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy11_3`

Adjusted earnings projection for FY11

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy11_4`

Adjusted earnings projection for fiscal year 11 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_earnings_fy12_3`

Adjusted earnings projection for FY12

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy12_4`

Adjusted EPS projection for fiscal year 12

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_earnings_fy13_3`

Adjusted earnings per share (EPS) projection for fiscal year 13

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy14_3`

Projected earnings per share for fiscal year 14 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy15_3`

Fiscal year 15 EPS projection (adjusted)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_projected_earnings_fy15_4`

Projected EPS for fiscal year 15 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy15_5`

Adjusted earnings projection for fiscal year 15 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_earnings_fy1_3`

Adjusted earnings per share (EPS) projection for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy1_4`

Adjusted earnings projection for fiscal year 1 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_earnings_fy2_3`

Adjusted earnings per share (EPS) projection for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy3_3`

Projected earnings per share for fiscal year 3 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy4_3`

Adjusted earnings projection for FY4

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy5_2`

Adjusted earnings per share (EPS) projection for fiscal year 5

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy6`

Adjusted earnings per share (EPS) projection for fiscal year 6 in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_projected_earnings_fy6_2`

Adjusted earnings projection for FY6

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy7`

Fiscal year 7 EPS projection (adjusted)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_projected_earnings_fy7_3`

Projected earnings per share for fiscal year 7 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy7_4`

Adjusted earnings projection for fiscal year 7 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_projected_earnings_fy8_3`

Adjusted earnings per share (EPS) projection for fiscal year 8

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy9_3`

Projected EPS for fiscal year 9 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_projected_earnings_fy9_4`

Adjusted EPS projection for fiscal year 9

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_steady_state_dividend_payout_rate`

Dividend payout rate at steady state

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_steady_state_dividend_payout_rate_2`

Dividend payout rate assumed at steady state in the valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_steady_state_dividend_payout_rate_3`

Dividend payout rate at steady state

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_steady_state_growth_earnings`

Long-run steady-state earnings growth rate assumed in the intrinsic value model (percent per year)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_steady_state_growth_earnings_2`

Long-run steady-state earnings growth rate assumed in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_steady_state_growth_earnings_3`

Growth rate of earnings at steady state

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_steady_state_year_dividends`

Year in which dividends reach steady state in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_steady_state_year_dividends_2`

Year in which the company reaches a steady-state level of dividends in the valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_steady_state_year_dividends_3`

Year in which dividends reach steady state in the model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_steady_state_year_dividends_4`

Year in which the company reaches steady-state dividends in the projection

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `iv_steady_state_year_earnings`

Year in which earnings reach steady state in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `iv_steady_state_year_earnings_2`

Year in which the company reaches steady-state earnings growth in the valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `iv_steady_state_year_earnings_3`

Year in which earnings growth reaches steady state in the model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9434 (94.34%)
- Value score: Not reported

### `iv_warranted_f12m_pe`

Warranted forward 12-month price-to-earnings ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9837 (98.37%)
- Value score: Not reported

### `iv_warranted_f12m_pe_2`

Warranted forward 12-month price-to-earnings (P/E) ratio implied by the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9839 (98.39%)
- Value score: Not reported

### `iv_warranted_f12m_pe_3`

Warranted forward 12-month price-to-earnings (P/E) ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.943 (94.30%)
- Value score: Not reported

### `last_fiscal_year_pe_ratio`

Price-to-earnings ratio for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.979 (97.90%)
- Value score: Not reported

### `market_implied_5yr_eps_cagr_dlr1`

Market-implied 5-year EPS compound annual growth rate based on current price

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9655 (96.55%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_14d`

Percentage change in mean earnings estimate for the next 12 months over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9978 (99.78%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_14d_2`

Percentage change in the mean earnings estimate for the next 12 months over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9978 (99.78%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_14d_4`

Percentage change in the mean earnings estimate for the next 12 months (F12M) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_14d_7`

Percentage change in the mean earnings estimate for the next 12 months (F12M), aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_30d`

Percentage change in the mean earnings estimate for the next 12 months over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9967 (99.67%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_30d_2`

Percentage change in the mean earnings estimate for the next 12 months (F12M) over the past 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9967 (99.67%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_30d_5`

Percentage change in the mean earnings estimate for the forward 12 months, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_30d_6`

Percentage change in the mean earnings estimate for the next 12 months over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_60d`

Percentage change in the mean earnings estimate for the next 12 months, aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_60d_3`

Percentage change in the mean earnings estimate for the next 12 months over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_60d_4`

Percentage change in mean earnings estimate for the next 12 months over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_60d_6`

Percentage change in mean earnings estimate for the next 12 months, aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_7d_2`

Percentage change in mean earnings estimate for the next 12 months over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_7d_4`

Percentage change in mean earnings estimate for the next 12 months (F12M), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_7d_5`

Percentage change in mean earnings estimate for the next 12 months, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_90d`

Percentage change in the mean earnings estimate for the next 12 months (F12M) over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9857 (98.57%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_90d_2`

Percentage change in the mean earnings estimate for the next 12 months over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9959 (99.59%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_90d_21`

Percentage change in the mean earnings estimate for the next 12 months over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9959 (99.59%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_earnings_90d_7`

Percentage change in the mean earnings estimate for the next 12 months (F12M) over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9857 (98.57%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_14d_2`

Percentage change in mean EBITDA estimate for the next 12 months (F12M), aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9407 (94.07%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_14d_3`

Percentage change in the mean forward 12 month EBITDA estimate over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9407 (94.07%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_14d_4`

Percentage change in the mean EBITDA estimate for the forward 12 months, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9471 (94.71%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_14d_7`

Percentage change in the mean EBITDA estimate for the next 12 months over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9471 (94.71%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_30d`

Percentage change in the mean EBITDA estimate for the next 12 months (F12M) over the past 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9389 (93.89%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_30d_3`

Percentage change in the mean EBITDA estimate for the next 12 months over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9389 (93.89%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_30d_4`

Percentage change in mean EBITDA estimate over the next 12 months (F12M), aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9464 (94.64%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_30d_7`

Percentage change in the mean EBITDA estimate for the next 12 months over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9464 (94.64%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_60d`

Percentage change in mean EBITDA estimate for the next 12 months (F12M) over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9369 (93.69%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_60d_4`

Percentage change in the mean EBITDA estimate for the next 12 months over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9452 (94.52%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_60d_5`

Percentage change in the mean EBITDA estimate for the next 12 months (F12M) over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9452 (94.52%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_7d_3`

Percentage change in the mean EBITDA estimate for the next 12 months over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9416 (94.16%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_7d_4`

Percentage change in mean EBITDA estimate over the next 12 months (F12M), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_7d_7`

Percentage change in the mean EBITDA estimate for the next 12 months (F12M) over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_90d`

Percentage change in mean EBITDA estimate over the next 12 months in the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9351 (93.51%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_90d_2`

Percentage change in the mean EBITDA estimate for the next 12 months over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9351 (93.51%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_90d_3`

Percentage change in the mean EBITDA estimate for the next 12 months over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.944 (94.40%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_ebitda_90d_6`

Percentage change in the mean EBITDA estimate for the next 12 months (F12M) over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.944 (94.40%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_14d`

Percentage change in mean revenue estimate for the next 12 months (F12M), aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9866 (98.66%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_14d_2`

Percentage change in mean revenue estimate for the next 12 months over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9967 (99.67%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_14d_7`

Percentage change in the mean revenue estimate for the next 12 months over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9866 (98.66%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_30d_2`

Percentage change in the mean revenue estimate for the next 12 months over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9956 (99.56%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_30d_3`

Percentage change in the mean revenue estimate for the next 12 months (F12M) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9956 (99.56%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_30d_5`

Percentage change in mean revenue estimate for the next 12 months over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9862 (98.62%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_30d_6`

Percentage change in the mean revenue estimate for the next 12 months (F12M), aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9862 (98.62%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_60d`

Percentage change in the mean revenue estimate for the next 12 months over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9951 (99.51%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_60d_2`

Percentage change in mean revenue estimate for the next 12 months (F12M), aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9951 (99.51%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_60d_4`

Percentage change in mean revenue estimate for the next 12 months (F12M), aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9856 (98.56%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_60d_7`

Percentage change in the mean revenue estimate for the next 12 months (F12M) over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9856 (98.56%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_7d`

Percentage change in the mean revenue estimate for the next 12 months over the past 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_7d_2`

Percentage change in the mean revenue estimate for the next 12 months over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9973 (99.73%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_7d_4`

Percentage change in the mean revenue estimate for the next 12 months over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9867 (98.67%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_7d_6`

Percentage change in the mean revenue estimate for the next 12 months (F12M), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9867 (98.67%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_90d_2`

Percentage change in the mean revenue estimate for the next 12 months over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_90d_21`

Percentage change in the mean revenue estimate for the next 12 months, aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_90d_5`

Percentage change in the mean revenue estimate for the forward 12 months, aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `mean_estimate_change_pct_f12m_revenue_90d_7`

Percentage change in the mean revenue estimate for the next 12 months (F12M), aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_14d`

Percentage change in mean earnings estimate for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9897 (98.97%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_14d_2`

Percentage change in the mean earnings estimate for fiscal quarter 1 (FQ1) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9897 (98.97%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_14d_5`

Percentage change in the mean earnings estimate for fiscal quarter 1 (FQ1) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_14d_6`

Percentage change in the mean earnings estimate for fiscal quarter 1 (FQ1), aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_30d`

Percentage change in mean earnings estimate for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_30d_3`

Percentage change in the mean earnings estimate for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_30d_5`

Percentage change in the mean earnings estimate for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9847 (98.47%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_30d_6`

Percentage change in the mean earnings estimate for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9847 (98.47%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_60d`

Percentage change in the mean earnings estimate for fiscal quarter 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9878 (98.78%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_60d_2`

Percentage change in the mean earnings estimate for fiscal quarter 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9878 (98.78%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_60d_4`

Percentage change in the mean earnings estimate for fiscal quarter 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_60d_6`

Percentage change in the mean earnings estimate for fiscal quarter 1 (FQ1) over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_7d_2`

Percentage change in mean earnings estimate for fiscal quarter 1 (FQ1), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9904 (99.04%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_7d_4`

Percentage change in the mean earnings estimate for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9851 (98.51%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_7d_7`

Percentage change in the mean earnings estimate for fiscal quarter 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9851 (98.51%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_90d_2`

Mean estimate change percentage for fiscal quarter 1 earnings over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9874 (98.74%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_90d_3`

Percentage change in the mean earnings estimate for fiscal quarter 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9835 (98.35%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_earnings_90d_6`

Percentage change in the mean earnings estimate for fiscal quarter 1 aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9835 (98.35%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_14d`

Mean percentage change in fiscal quarter 1 EBITDA estimates over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9106 (91.06%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_14d_4`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9346 (93.46%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_14d_6`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9346 (93.46%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_30d`

Mean percentage change in EBITDA estimates for Fiscal Quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9338 (93.38%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_30d_2`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9088 (90.88%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_30d_3`

Percentage change in the mean EBITDA estimate for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9088 (90.88%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_30d_6`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9338 (93.38%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_60d`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9325 (93.25%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_60d_3`

Percent change in the mean analyst estimate for current quarter EBITDA over the last 60 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9065 (90.65%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_60d_3a`

Percentage change in the mean EBITDA estimate for fiscal quarter 1, aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9065 (90.65%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_60d_5`

Percentage change in mean EBITDA estimate for fiscal quarter 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9325 (93.25%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_60da`

Percentage change in the mean EBITDA estimate for fiscal quarter 1 (FQ1), aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9065 (90.65%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_7d_2`

Mean percentage change in analysts’ EBITDA estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9118 (91.18%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_7d_4`

Mean percentage change in EBITDA estimates for fiscal quarter 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_7d_6`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_90d`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the past 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9049 (90.49%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_90d_3`

Percentage change in the mean EBITDA estimate for fiscal quarter 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9313 (93.13%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_90d_3a`

Percentage change in the mean EBITDA estimate for fiscal quarter 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9049 (90.49%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_ebitda_90d_6`

Mean percentage change in EBITDA estimates for fiscal quarter 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9313 (93.13%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_14d`

Percentage change in the mean revenue estimate for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9828 (98.28%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_14d_2`

Percentage change in mean revenue estimate for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9856 (98.56%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_14d_7`

Percentage change in the mean revenue estimate for fiscal quarter 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9828 (98.28%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_30d`

Percentage change in the mean revenue estimate for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_30d_2`

Percentage change in the mean revenue estimate for fiscal quarter 1, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_30d_4`

Percentage change in the mean revenue estimate for fiscal quarter 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_30d_6`

Percentage change in the mean revenue estimate for fiscal quarter 1 (FQ1) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_60d_2`

Percentage change in the mean revenue estimate for fiscal quarter 1, aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9833 (98.33%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_60d_3`

Percentage change in the mean revenue estimate for fiscal quarter 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9833 (98.33%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_60d_5`

Percentage change in mean revenue estimate for fiscal quarter 1 (FQ1), aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9817 (98.17%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_60d_6`

Percentage change in mean revenue estimate for fiscal quarter 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9817 (98.17%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_7d_2`

Percentage change in the mean revenue estimate for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9865 (98.65%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_7d_3`

Percentage change in the mean revenue estimate for fiscal quarter 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9865 (98.65%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_7d_4`

Percentage change in the mean FQ1 revenue estimate over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.983 (98.30%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_7d_6`

Percentage change in the mean revenue estimate for fiscal quarter 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.983 (98.30%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_90d`

Percent change in the mean revenue estimate for the first fiscal quarter over the past 90 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9825 (98.25%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_90d_2`

Mean percentage change in revenue estimates for fiscal quarter 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9825 (98.25%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_90d_3`

Mean percentage change in revenue estimates for fiscal quarter 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9809 (98.09%)
- Value score: Not reported

### `mean_estimate_change_pct_fq1_revenue_90d_6`

Percentage change in the mean revenue estimate for fiscal quarter 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9809 (98.09%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_14d_2`

Percentage change in the mean earnings estimate for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9887 (98.87%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_14d_3`

Percentage change in the mean FQ2 earnings estimate over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9887 (98.87%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_14d_4`

Mean percentage change in earnings estimates for Fiscal Quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_14d_5`

Percentage change in the mean earnings estimate for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_30d`

Percentage change in mean earnings estimate for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_30d_2`

Mean percentage change in earnings estimates for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_30d_5`

Percentage change in the mean earnings estimate for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_30d_7`

Percentage change in the mean earnings estimate for fiscal quarter 2 (FQ2) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_60d_2`

Mean percentage change in earnings estimates for fiscal quarter 2 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_60d_4`

Mean percentage change in earnings estimates for fiscal quarter 2 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9834 (98.34%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_60d_5`

Percentage change in the mean analyst earnings estimate for fiscal quarter 2, aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9834 (98.34%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_7d`

Mean percentage change in earnings estimates for fiscal quarter 2 over the past 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9895 (98.95%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_7d_4`

Mean percentage change in earnings estimates for Fiscal Quarter 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_7d_5`

Mean percentage change in earnings estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_90d`

Mean percentage change in earnings estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9826 (98.26%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_90d_2`

Mean percentage change in earnings estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9862 (98.62%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_90d_3`

Percentage change in the mean FQ2 earnings estimate over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9862 (98.62%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_earnings_90d_4`

Mean percentage change in earnings estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9826 (98.26%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_14d_2`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.908 (90.80%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_14d_4`

Mean percentage change in EBITDA estimates for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9334 (93.34%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_14d_4a`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.908 (90.80%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_14d_6`

Percentage change in the mean EBITDA estimate for fiscal quarter 2 (FQ2) over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9334 (93.34%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_30d_2`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9061 (90.61%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_30d_21`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9061 (90.61%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_30d_4`

Percentage change in the mean EBITDA estimate for fiscal quarter 2 (FQ2) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9324 (93.24%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_30d_5`

Percentage change in mean EBITDA estimate for fiscal quarter 2 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9324 (93.24%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_60d_3`

Percentage change in the mean FQ2 EBITDA estimate over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.904 (90.40%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_60d_4`

Mean percentage change in EBITDA estimates for Fiscal Quarter 2, aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9307 (93.07%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_60d_6`

Percent change in the consensus mean FQ2 EBITDA estimate over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9307 (93.07%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_7d`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9092 (90.92%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_7d_3`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9092 (90.92%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_7d_4`

Mean percentage change in EBITDA estimates for fiscal quarter 2, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9338 (93.38%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_7d_6`

Percentage change in the mean EBITDA estimate for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9338 (93.38%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_90d_2`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9018 (90.18%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_90d_4`

Mean percentage change in EBITDA estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9289 (92.89%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_ebitda_90d_5`

Percent change in the consensus mean FQ2 EBITDA estimate over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9289 (92.89%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_14d_2`

Percentage change in the mean revenue estimate for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9838 (98.38%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_14d_4`

Mean percentage change in revenue estimates for fiscal quarter 2, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9819 (98.19%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_14d_5`

Mean percentage change in revenue estimates for fiscal quarter 2 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9819 (98.19%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_30d`

Percent change in the mean revenue estimate for the second fiscal quarter over the past 30 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9825 (98.25%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_30d_3`

Percentage change in the mean revenue estimate for fiscal quarter 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9825 (98.25%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_30d_4`

Mean percentage change in revenue estimates for Fiscal Quarter 2, aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_30d_6`

Percentage change in the mean revenue estimate for fiscal quarter 2 (FQ2) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_60d`

Mean percentage change in revenue estimates for fiscal quarter 2 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_60d_3`

Percentage change in the mean FQ2 revenue estimate over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_60d_5`

Percentage change in the mean revenue estimate for fiscal quarter 2 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9805 (98.05%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_60d_7`

Mean percentage change in revenue estimates for fiscal quarter 2 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9805 (98.05%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_7d_2`

Percentage change in mean revenue estimate for fiscal quarter 2 (FQ2), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_7d_4`

Percentage change in mean revenue estimate for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.982 (98.20%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_7d_6`

Percentage change in the mean revenue estimate for fiscal quarter 2 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.982 (98.20%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_90d`

Mean percentage change in revenue estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9803 (98.03%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_90d_2`

Mean percentage change in revenue estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9803 (98.03%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_90d_4`

Mean percentage change in revenue estimates for fiscal quarter 2, aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9795 (97.95%)
- Value score: Not reported

### `mean_estimate_change_pct_fq2_revenue_90d_5`

Mean percentage change in analysts’ revenue estimates for fiscal quarter 2 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9795 (97.95%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_14d`

Percentage change in mean FY1 earnings estimate over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9981 (99.81%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_14d_2`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9981 (99.81%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_14d_5`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_14d_7`

Percent change in the consensus mean FY1 earnings estimate over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_30d`

Percentage change in mean earnings estimate for fiscal year 1 (FY1), aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9971 (99.71%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_30d_3`

Percentage change in the mean FY1 earnings estimate over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9971 (99.71%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_30d_4`

Percentage change in mean earnings estimate for fiscal year 1 (FY1), aggregated over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_30d_6`

Percentage change in mean earnings estimate for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9873 (98.73%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_60d_2`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9967 (99.67%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_60d_4`

Percentage change in mean earnings estimate for fiscal year 1 (FY1), aggregated over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_60d_7`

Percentage change in the mean earnings estimate for fiscal year 1 (FY1) over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_7d`

Percentage change in mean earnings estimate for fiscal year 1 (FY1), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_7d_3`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_7d_4`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_7d_6`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9876 (98.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_90d_2`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9966 (99.66%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_90d_3`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_90d_31`

Percentage change in the mean FY1 earnings estimate over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9966 (99.66%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_earnings_90d_6`

Percentage change in the mean earnings estimate for fiscal year 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_14d_2`

Percentage change in the mean EBITDA estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_14d_5`

Percentage change in mean EBITDA estimate for fiscal year 1, aggregated over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9479 (94.79%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_14d_7`

Percentage change in the mean EBITDA estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9479 (94.79%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_30d`

Percentage change in mean EBITDA estimate for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9397 (93.97%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_30d_3`

Percentage change in the mean FY1 EBITDA estimate over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9397 (93.97%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_30d_4`

Percentage change in the consensus mean FY1 EBITDA estimate over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9472 (94.72%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_30d_6`

Percentage change in the mean EBITDA estimate for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9472 (94.72%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_60d`

Percentage change in the consensus mean FY1 EBITDA estimate over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9462 (94.62%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_60d_2`

Percentage change in mean FY1 EBITDA estimate over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9376 (93.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_60d_21`

Percentage change in mean EBITDA estimate for fiscal year 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9376 (93.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_60d_6`

Percentage change in the mean EBITDA estimate for fiscal year 1 (FY1) over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9462 (94.62%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_7d_2`

Percentage change in mean EBITDA estimate for fiscal year 1 (FY1), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9426 (94.26%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_7d_3`

Percentage change in the consensus mean EBITDA estimate for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9426 (94.26%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_7d_4`

Percentage change in the consensus mean FY1 EBITDA estimate over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9481 (94.81%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_7d_7`

Percentage change in the mean EBITDA estimate for fiscal year 1 (FY1), aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9481 (94.81%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_90d_2`

Percentage change in mean EBITDA estimate for fiscal year 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9361 (93.61%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_90d_3`

Percentage change in mean EBITDA estimate for fiscal year 1 (FY1), aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9451 (94.51%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_ebitda_90d_4`

Percentage change in the mean EBITDA estimate for fiscal year 1, aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9451 (94.51%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_14d_2`

Percentage change in the mean revenue estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.997 (99.70%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_14d_21`

Percentage change in the mean revenue estimate for fiscal year 1 (FY1) over the past 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.997 (99.70%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_14d_5`

Percentage change in the mean revenue estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_14d_7`

Percentage change in the mean revenue estimate for fiscal year 1 over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_30d_2`

Percentage change in the mean revenue estimate for fiscal year 1 (FY1) over the past 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.996 (99.60%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_30d_5`

Percentage change in the mean revenue estimate for fiscal year 1 over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9867 (98.67%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_30d_6`

Percentage change in the mean revenue estimate for fiscal year 1 (FY1) over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9867 (98.67%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_60d_2`

Percentage change in the mean revenue estimate for fiscal year 1 (FY1) over the past 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9956 (99.56%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_60d_3`

Percentage change in the mean FY1 revenue estimate over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9956 (99.56%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_60d_4`

Percentage change in the mean revenue estimate for fiscal year 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9862 (98.62%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_60d_5`

Percentage change in mean revenue estimate for fiscal year 1 over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9862 (98.62%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_7d_2`

Percentage change in the mean fiscal year 1 revenue estimate over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9976 (99.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_7d_3`

Percentage change in the mean revenue estimate for fiscal year 1 over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9976 (99.76%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_7d_5`

Mean percentage change in revenue estimate for fiscal year 1, aggregated over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_7d_7`

Percentage change in the mean FY1 revenue estimate over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_90d_2`

Percentage change in the consensus mean revenue estimate for fiscal year 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9954 (99.54%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_90d_21`

Percentage change in mean revenue estimate for fiscal year 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9954 (99.54%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_90d_5`

Mean percentage change in revenue estimate for fiscal year plus 1, aggregated over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9857 (98.57%)
- Value score: Not reported

### `mean_estimate_change_pct_fy1_revenue_90d_7`

Percentage change in the mean revenue estimate for fiscal year 1 over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9857 (98.57%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_earnings`

Mean estimated price-to-earnings ratio over the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_earnings_3`

Mean price-to-earnings ratio estimate for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_earnings_5`

Mean estimated price-to-earnings ratio over the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9766 (97.66%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_earnings_6`

Mean estimated price-to-earnings ratio for the next 12 months (forward 12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9766 (97.66%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_ebitda_2`

Mean estimated price-to-EBITDA ratio over the next 12 months (forward 12 months)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9347 (93.47%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_ebitda_3`

Mean estimated price-to-EBITDA ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9347 (93.47%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_ebitda_4`

Mean estimated price to EBITDA ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_ebitda_6`

Mean estimated price-to-EBITDA ratio for the next 12 months (forward 12 months)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_revenue_2`

Mean estimated price-to-revenue ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9966 (99.66%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_revenue_3`

Mean estimated price-to-revenue ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9966 (99.66%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_revenue_5`

Mean estimated price to revenue ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9851 (98.51%)
- Value score: Not reported

### `mean_estimate_price_ratio_f12m_revenue_6`

Mean estimated price-to-revenue ratio for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9851 (98.51%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_earnings_2`

Mean estimated price-to-earnings ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_earnings_3`

Mean price-to-earnings ratio estimate for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.985 (98.50%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_earnings_4`

Mean estimated price to earnings ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_earnings_6`

Mean estimated price-to-earnings ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9744 (97.44%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_ebitda_2`

Mean estimated price-to-EBITDA ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9319 (93.19%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_ebitda_5`

Mean estimated price-to-EBITDA ratio for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9401 (94.01%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_ebitda_7`

Mean estimated price-to-EBITDA ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9401 (94.01%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_revenue_2`

Mean price-to-revenue ratio estimate for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9962 (99.62%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_revenue_21`

Mean estimated price-to-revenue ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9962 (99.62%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_revenue_5`

Mean estimated price-to-revenue ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1_revenue_6`

Mean estimated price-to-revenue ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_earnings`

Mean estimated price-to-earnings ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_earnings_3`

Mean estimated price-to-earnings ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9886 (98.86%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_earnings_4`

Mean estimated price to earnings ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9774 (97.74%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_earnings_5`

Mean estimated price-to-earnings ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9774 (97.74%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_ebitda_2`

Mean estimated price-to-EBITDA ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.935 (93.50%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_ebitda_3`

Mean estimated price-to-EBITDA ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.935 (93.50%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_ebitda_4`

Mean estimated price-to-EBITDA ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9416 (94.16%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_ebitda_5`

Mean estimated price-to-EBITDA ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9416 (94.16%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_revenue`

Mean estimated price-to-revenue ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_revenue_2`

Mean estimated price-to-revenue ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_revenue_4`

Mean estimated price-to-revenue ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9847 (98.47%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy2_revenue_6`

Mean estimated price-to-revenue ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9847 (98.47%)
- Value score: Not reported

### `num_analysts_revising_down_curr_qtr_ebitda_30d`

Number of analysts who have lowered their current quarter EBITDA estimate in the past 30 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `num_analysts_revising_down_curr_qtr_revenue_7d`

Number of analysts who have lowered their current quarter revenue estimate in the past 7 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `num_analysts_revising_down_next_qtr_ebitda_30d`

Number of analysts who have lowered their next quarter EBITDA estimate in the past 30 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `num_analysts_revising_up_next_qtr_earnings_30d`

Number of analysts who have raised their next quarter earnings estimate in the past 30 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `num_analysts_revising_up_next_qtr_revenue_14d`

Number of analysts who have raised their next quarter revenue estimate in the past 14 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `pct_change_mean_estimate_curr_qtr_earnings_7d`

Percent change in the mean analyst estimate for current quarter earnings over the past 7 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9904 (99.04%)
- Value score: Not reported

### `pct_change_mean_estimate_curr_qtr_earnings_90d`

Percent change in the mean analyst estimate for current quarter earnings over the past 90 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9874 (98.74%)
- Value score: Not reported

### `pct_change_mean_estimate_curr_qtr_ebitda_14d`

Percent change in the mean analyst estimate for current quarter EBITDA over the past 14 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9106 (91.06%)
- Value score: Not reported

### `pct_change_mean_estimate_curr_qtr_ebitda_7d`

Percent change in the mean analyst estimate for current quarter EBITDA over the past 7 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9118 (91.18%)
- Value score: Not reported

### `pct_change_mean_estimate_curr_qtr_revenue_14d`

Percent change in the mean analyst estimate for current quarter revenue over the past 14 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9856 (98.56%)
- Value score: Not reported

### `pct_change_mean_estimate_fwd_12mo_ebitda_7d`

Percent change in the mean analyst estimate for forward 12-month EBITDA over the past 7 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9416 (94.16%)
- Value score: Not reported

### `pct_change_mean_estimate_next_qtr_earnings_60d`

Percent change in the mean analyst estimate for next quarter earnings over the past 60 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `pct_change_mean_estimate_next_qtr_earnings_7d`

Percent change in the mean analyst estimate for next quarter earnings over the past 7 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9895 (98.95%)
- Value score: Not reported

### `pct_change_mean_estimate_next_qtr_ebitda_60d`

Percent change in the mean analyst estimate for next quarter EBITDA over the past 60 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.904 (90.40%)
- Value score: Not reported

### `pct_change_mean_estimate_next_qtr_ebitda_90d`

Percent change in the mean analyst estimate for next quarter EBITDA over the past 90 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9018 (90.18%)
- Value score: Not reported

### `pct_change_mean_estimate_next_qtr_revenue_14d`

Percent change in the mean analyst estimate for next quarter revenue over the past 14 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9838 (98.38%)
- Value score: Not reported

### `pct_change_mean_estimate_next_qtr_revenue_7d`

Percent change in the mean analyst estimate for next quarter revenue over the past 7 days.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `pred_surprise_next_qtr_ebitda`

Difference between SmartEstimate and mean analyst estimate for next quarter EBITDA, in local currency.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `pred_surprise_next_qtr_revenue`

Difference between SmartEstimate and mean analyst estimate for current quarter revenue, in local currency.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `pred_surprise_next_qtr_revenue_2`

Difference between SmartEstimate and mean analyst estimate for next quarter revenue, in local currency.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `pred_surprise_pct_curr_fy_ebitda`

Percent difference between SmartEstimate and mean analyst estimate for current fiscal year EBITDA.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9426 (94.26%)
- Value score: Not reported

### `pred_surprise_pct_curr_qtr_earnings`

Percent difference between SmartEstimate and mean analyst estimate for current quarter earnings.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9905 (99.05%)
- Value score: Not reported

### `pred_surprise_pct_curr_qtr_ebitda`

Percent difference between SmartEstimate and mean analyst estimate for current quarter EBITDA.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9125 (91.25%)
- Value score: Not reported

### `pred_surprise_pct_fwd_12mo_earnings`

Percent difference between SmartEstimate and mean analyst estimate for forward 12-month earnings.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `pred_surprise_pct_next_qtr_revenue`

Percent difference between SmartEstimate and mean analyst estimate for next quarter revenue.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `pred_surprise_pct_next_qtr_revenue_2`

Percent difference between SmartEstimate and mean analyst estimate for next quarter revenue.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `predicted_surprise_f12m_earnings_2`

Predicted earnings surprise for net earnings over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `predicted_surprise_f12m_earnings_21`

Predicted earnings surprise for net earnings over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `predicted_surprise_f12m_earnings_5`

Predicted earnings surprise for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `predicted_surprise_f12m_earnings_7`

Predicted earnings surprise over the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `predicted_surprise_f12m_ebitda_2`

Predicted surprise in forward 12 month EBITDA

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `predicted_surprise_f12m_ebitda_21`

Predicted percentage surprise in EBITDA over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `predicted_surprise_f12m_ebitda_4`

Predicted surprise in EBITDA over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9469 (94.69%)
- Value score: Not reported

### `predicted_surprise_f12m_ebitda_6`

Predicted earnings surprise for EBITDA over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9469 (94.69%)
- Value score: Not reported

### `predicted_surprise_f12m_revenue_2`

Predicted revenue surprise over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `predicted_surprise_f12m_revenue_21`

Predicted revenue surprise for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `predicted_surprise_f12m_revenue_4`

Predicted surprise in revenue over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9858 (98.58%)
- Value score: Not reported

### `predicted_surprise_f12m_revenue_6`

StarMine predicted revenue surprise over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9858 (98.58%)
- Value score: Not reported

### `predicted_surprise_fq1_earnings_2`

Predicted earnings surprise (absolute) for fiscal quarter 1 (FQ1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9905 (99.05%)
- Value score: Not reported

### `predicted_surprise_fq1_earnings_3`

Predicted earnings surprise for net earnings in fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9905 (99.05%)
- Value score: Not reported

### `predicted_surprise_fq1_earnings_5`

Predicted earnings surprise for fiscal quarter 1 (absolute)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `predicted_surprise_fq1_earnings_6`

Predicted surprise in earnings for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `predicted_surprise_fq1_ebitda_2`

StarMine predicted EBITDA surprise amount for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9125 (91.25%)
- Value score: Not reported

### `predicted_surprise_fq1_ebitda_3`

Difference between the SmartEstimate and consensus mean for first fiscal quarter EBITDA.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9125 (91.25%)
- Value score: Not reported

### `predicted_surprise_fq1_ebitda_4`

Predicted EBITDA surprise amount for fiscal quarter 1 (FQ1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `predicted_surprise_fq1_ebitda_6`

StarMine predicted EBITDA surprise amount for fiscal quarter 1 (difference between actual and consensus)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `predicted_surprise_fq1_revenue_2`

Predicted revenue surprise for fiscal quarter 1 (FQ1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `predicted_surprise_fq1_revenue_4`

Predicted surprise in revenue for Fiscal Quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9822 (98.22%)
- Value score: Not reported

### `predicted_surprise_fq1_revenue_7`

Predicted revenue surprise amount for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9822 (98.22%)
- Value score: Not reported

### `predicted_surprise_fq2_earnings_2`

StarMine predicted earnings surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `predicted_surprise_fq2_earnings_3`

StarMine predicted earnings surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `predicted_surprise_fq2_earnings_5`

StarMine predicted earnings surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `predicted_surprise_fq2_earnings_6`

Predicted surprise amount for fiscal quarter 2 earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `predicted_surprise_fq2_ebitda_2`

StarMine predicted EBITDA surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `predicted_surprise_fq2_ebitda_3`

StarMine predicted EBITDA surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9339 (93.39%)
- Value score: Not reported

### `predicted_surprise_fq2_ebitda_7`

Predicted EBITDA surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9339 (93.39%)
- Value score: Not reported

### `predicted_surprise_fq2_revenue_2`

StarMine predicted revenue surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `predicted_surprise_fq2_revenue_3`

StarMine predicted revenue surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `predicted_surprise_fq2_revenue_5`

Predicted revenue surprise amount for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `predicted_surprise_fy1_earnings`

Predicted earnings surprise (absolute) for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `predicted_surprise_fy1_earnings_3`

Predicted earnings surprise amount for net earnings in fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `predicted_surprise_fy1_earnings_4`

Predicted earnings surprise for Fiscal Year 1 (absolute)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `predicted_surprise_fy1_earnings_6`

Predicted earnings surprise for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `predicted_surprise_fy1_ebitda`

Predicted earnings surprise for EBITDA in fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9426 (94.26%)
- Value score: Not reported

### `predicted_surprise_fy1_ebitda_3`

Predicted EBITDA surprise for fiscal year 1 (next fiscal year)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9426 (94.26%)
- Value score: Not reported

### `predicted_surprise_fy1_ebitda_4`

Predicted surprise in EBITDA for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `predicted_surprise_fy1_ebitda_6`

Predicted EBITDA surprise for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `predicted_surprise_fy1_revenue_2`

Predicted earnings surprise (absolute value) for fiscal year 1 revenue

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `predicted_surprise_fy1_revenue_3`

Predicted revenue surprise for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `predicted_surprise_fy1_revenue_4`

Predicted surprise in revenue for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `predicted_surprise_fy1_revenue_5`

Predicted revenue surprise for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `predicted_surprise_fy2_earnings`

Predicted earnings surprise (absolute) for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `predicted_surprise_fy2_earnings_2`

Predicted surprise in FY2 earnings versus consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `predicted_surprise_fy2_earnings_4`

Predicted earnings surprise for Fiscal Year 2 (absolute)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `predicted_surprise_fy2_earnings_6`

Predicted earnings surprise for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `predicted_surprise_fy2_ebitda`

Predicted surprise in EBITDA for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9424 (94.24%)
- Value score: Not reported

### `predicted_surprise_fy2_ebitda_5`

Predicted EBITDA surprise for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `predicted_surprise_fy2_ebitda_7`

Predicted earnings surprise for EBITDA in fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `predicted_surprise_fy2_revenue`

Predicted revenue surprise for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `predicted_surprise_fy2_revenue_3`

Predicted revenue surprise for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9861 (98.61%)
- Value score: Not reported

### `predicted_surprise_fy2_revenue_6`

Predicted revenue surprise for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9861 (98.61%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_earnings_3`

Predicted percentage earnings surprise for net earnings over the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_earnings_5`

Predicted percentage surprise in net earnings over the forward 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_earnings_6`

Predicted percentage surprise in net earnings over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_ebitda_2`

Predicted percentage earnings surprise for EBITDA over the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_ebitda_3`

Predicted percentage surprise in EBITDA over the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_ebitda_5`

Predicted percentage earnings surprise for EBITDA over the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9469 (94.69%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_ebitda_7`

Predicted percentage surprise in EBITDA over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9469 (94.69%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_revenue`

Predicted percentage surprise in revenue for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_revenue_2`

Predicted percentage surprise in revenue over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_revenue_4`

Predicted percentage revenue surprise over the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9858 (98.58%)
- Value score: Not reported

### `predicted_surprise_pct_f12m_revenue_6`

Predicted revenue surprise percentage for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9858 (98.58%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_earnings`

Predicted percentage earnings surprise for net earnings for Fiscal Quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_earnings_3`

Predicted percentage surprise in FQ1 earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9905 (99.05%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_earnings_5`

Predicted percentage earnings surprise for fiscal quarter 1 (FQ1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_ebitda_2`

StarMine predicted percentage surprise in EBITDA for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9125 (91.25%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_ebitda_3`

Predicted percentage EBITDA surprise for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_ebitda_6`

Predicted percentage EBITDA surprise for fiscal quarter 1 (FQ1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_revenue_2`

Predicted percentage revenue surprise for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_revenue_21`

Predicted percentage revenue surprise for fiscal quarter 1 (FQ1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_revenue_4`

Predicted revenue surprise for fiscal quarter 1 (FQ1), expressed as a percentage

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9822 (98.22%)
- Value score: Not reported

### `predicted_surprise_pct_fq1_revenue_6`

Predicted percentage revenue surprise for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9822 (98.22%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_earnings_2`

StarMine predicted percentage earnings surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_earnings_4`

StarMine predicted percentage earnings surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_earnings_5`

StarMine predicted percentage earnings surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_earnings_7`

Predicted percentage earnings surprise for fiscal quarter 2 (FQ2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_ebitda`

Predicted percentage EBITDA surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_ebitda_3`

StarMine predicted percentage EBITDA surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_ebitda_4`

Predicted percentage EBITDA surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9339 (93.39%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_ebitda_6`

Predicted percentage EBITDA surprise for fiscal quarter 2 (FQ2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9339 (93.39%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_revenue_3`

Predicted percentage revenue surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `predicted_surprise_pct_fq2_revenue_5`

Predicted percentage revenue surprise for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_earnings_2`

StarMine predicted percentage earnings surprise for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_earnings_4`

Predicted percentage earnings surprise for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_earnings_5`

Predicted percentage earnings surprise for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_earnings_7`

Predicted percentage earnings surprise for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_ebitda`

Predicted percentage earnings surprise for EBITDA in fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_ebitda_5`

Predicted percentage surprise in EBITDA for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_revenue_2`

Predicted percentage revenue surprise for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_revenue_4`

Predicted percentage revenue surprise for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `predicted_surprise_pct_fy1_revenue_7`

Predicted percentage surprise in revenue for fiscal year 1 relative to consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_earnings_2`

Predicted earnings surprise percentage for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_earnings_4`

Predicted percentage earnings surprise for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_earnings_6`

Predicted percentage earnings surprise for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_ebitda_2`

Predicted percentage EBITDA surprise for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9424 (94.24%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_ebitda_4`

Predicted EBITDA surprise for fiscal year 2 (FY2), expressed as a percentage

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_ebitda_7`

Predicted percentage EBITDA surprise for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_revenue_2`

Predicted percentage surprise in revenue for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_revenue_21`

Predicted percentage revenue surprise for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_revenue_4`

Predicted revenue surprise for fiscal year 2 (FY2), expressed as a percentage

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9861 (98.61%)
- Value score: Not reported

### `predicted_surprise_pct_fy2_revenue_5`

Predicted percentage revenue surprise for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9861 (98.61%)
- Value score: Not reported

### `price_intrinsic_value_industry_rank`

Industry-relative percentile rank of Price to Intrinsic Value (floating point)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9748 (97.48%)
- Value score: Not reported

### `price_intrinsic_value_industry_rank_2`

Industry percentile rank (floating point) for the Price to Intrinsic Value ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9746 (97.46%)
- Value score: Not reported

### `price_intrinsic_value_region_rank`

Price to Intrinsic Value region percentile rank (floating-point)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.984 (98.40%)
- Value score: Not reported

### `price_intrinsic_value_region_rank_2`

Percentile rank (floating-point) of the stock’s price-to-intrinsic value within its region

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `price_intrinsic_value_sector_rank`

Sector-relative percentile rank of Price to Intrinsic Value (floating point)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.984 (98.40%)
- Value score: Not reported

### `price_to_intrinsic_value_industry_rank_3`

Industry percentile rank (floating-point) of Price to Intrinsic Value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9239 (92.39%)
- Value score: Not reported

### `price_to_intrinsic_value_industry_rank_4`

Industry-relative percentile rank (floating-point) of Price to Intrinsic Value

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9555 (95.55%)
- Value score: Not reported

### `price_to_intrinsic_value_ratio`

Current price relative to intrinsic value (Price/Intrinsic Value ratio)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `price_to_intrinsic_value_ratio_2`

Price to Intrinsic Value ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `price_to_intrinsic_value_ratio_2a`

Price to Intrinsic Value ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.984 (98.40%)
- Value score: Not reported

### `price_to_intrinsic_value_ratio_3`

Price to Intrinsic Value ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9432 (94.32%)
- Value score: Not reported

### `price_to_intrinsic_value_region_rank_3`

Price to Intrinsic Value Region Rank as float

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9432 (94.32%)
- Value score: Not reported

### `price_to_intrinsic_value_region_rank_4`

Region-relative percentile rank (floating-point) of the Price to Intrinsic Value ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `price_to_intrinsic_value_sector_rank_2`

Percentile rank (floating point) of the price-to-intrinsic-value ratio within the sector

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9431 (94.31%)
- Value score: Not reported

### `price_to_intrinsic_value_sector_rank_3`

Sector-relative percentile rank (floating-point) of the price-to-intrinsic value ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9838 (98.38%)
- Value score: Not reported

### `price_to_intrinsic_value_sector_rank_4`

Sector-relative percentile rank (floating-point) of the price to intrinsic value ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.966 (96.60%)
- Value score: Not reported

### `projected_dividends_fy10_dlr1`

Dividends per share (DPS) projection for fiscal year 10

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy11_dlr1`

Dividends per share (DPS) projection for fiscal year 11

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy12_dlr1`

Fiscal year 12 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy14_3`

Dividends per share (DPS) projection for fiscal year 14

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy15_3`

Dividends per share (DPS) projection for fiscal year 15

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy1_3`

Dividends per share (DPS) projection for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9927 (99.27%)
- Value score: Not reported

### `projected_dividends_fy2_3`

Dividends per share (DPS) projection for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy3_dlr1`

Fiscal year 3 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy4_3`

Fiscal year 4 dividends per share estimate (DPS)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy6_3`

Dividends per share (DPS) projection for fiscal year 6

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_dividends_fy7_3`

Dividends per share (DPS) projection for fiscal year 7

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy10_3`

Adjusted earnings projection for fiscal year 10 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy13_3`

Adjusted EPS projection for fiscal year 13

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy14_dlr1`

Adjusted EPS projection for fiscal year 14

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy2_dlr1`

Adjusted earnings projection for fiscal year 2 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy3_3`

Adjusted earnings projection for fiscal year 3 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy4_3`

Adjusted earnings projection for fiscal year 4 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy5_3`

Adjusted earnings projection for fiscal year 5 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy6_3`

Adjusted earnings projection for fiscal year 6 used in the intrinsic value model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `projected_earnings_fy8_3`

Adjusted EPS projection for fiscal year 8

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `recommendation_mean_change_14d_2`

Mean change in analyst recommendations over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9878 (98.78%)
- Value score: Not reported

### `recommendation_mean_change_14d_5`

Mean change in analyst recommendations over the last 14 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9878 (98.78%)
- Value score: Not reported

### `recommendation_mean_change_30d`

Mean change in analyst recommendations over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9978 (99.78%)
- Value score: Not reported

### `recommendation_mean_change_30d_3`

Mean change in analyst recommendations over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9978 (99.78%)
- Value score: Not reported

### `recommendation_mean_change_30d_5`

Mean change in analyst recommendations over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9875 (98.75%)
- Value score: Not reported

### `recommendation_mean_change_30d_6`

Mean change in analyst recommendations over the last 30 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9875 (98.75%)
- Value score: Not reported

### `recommendation_mean_change_60d_2`

Mean change in analyst recommendations over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `recommendation_mean_change_60d_7`

Mean change in analyst recommendations over the last 60 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `recommendation_mean_change_7d`

Mean change in analyst recommendations over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9996 (99.96%)
- Value score: Not reported

### `recommendation_mean_change_7d_2`

Mean change in analyst recommendations over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9878 (98.78%)
- Value score: Not reported

### `recommendation_mean_change_7d_21`

Mean change in analyst recommendations over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9996 (99.96%)
- Value score: Not reported

### `recommendation_mean_change_7d_7`

Mean change in analyst recommendations over the last 7 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9878 (98.78%)
- Value score: Not reported

### `recommendation_mean_change_90d_2`

Mean change in analyst recommendations over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9865 (98.65%)
- Value score: Not reported

### `recommendation_mean_change_90d_2a`

Mean change in analyst recommendations over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `recommendation_mean_change_90d_6`

Mean change in analyst recommendations over the last 90 days

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9865 (98.65%)
- Value score: Not reported

### `rel_val_buyback_yield_component_score`

Percentile rank (floating point) for the Buyback Yield component in the relative valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_buyback_yield_component_score_2`

Percentile rank (floating-point) for Buyback Yield

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_buyback_yield_component_score_3`

Percentile rank (floating-point) for the buyback yield component in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9844 (98.44%)
- Value score: Not reported

### `rel_val_buyback_yield_component_score_31`

Percentile rank (floating-point) for the Buyback Yield component in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9808 (98.08%)
- Value score: Not reported

### `rel_val_dividend_yield_component_score`

Percentile rank (floating point) for the Dividend Yield component in the relative valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9292 (92.92%)
- Value score: Not reported

### `rel_val_dividend_yield_component_score_2`

Percentile rank (floating-point) for Dividend Yield component

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9293 (92.93%)
- Value score: Not reported

### `rel_val_dividend_yield_component_score_3`

Percentile rank (floating-point) for the Dividend Yield component of the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9447 (94.47%)
- Value score: Not reported

### `rel_val_dividend_yield_component_score_31`

Percentile rank (floating-point) for Dividend Yield component

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.903 (90.30%)
- Value score: Not reported

### `rel_val_ev_ebitda_component_score`

Percentile rank (floating point) for the EV to EBITDA component in the relative valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.901 (90.10%)
- Value score: Not reported

### `rel_val_ev_ebitda_component_score_2`

Percentile rank (floating-point) for the EV/EBITDA component in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.901 (90.10%)
- Value score: Not reported

### `rel_val_ev_ebitda_component_score_3`

Percentile rank (floating-point) for the EV/EBITDA component of the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8858 (88.58%)
- Value score: Not reported

### `rel_val_ev_ebitda_component_score_31`

Percentile rank (floating-point) for EV/EBITDA component

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.899 (89.90%)
- Value score: Not reported

### `rel_val_ev_sales_component_score`

Percentile rank (floating-point) of the EV/Sales component within the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8508 (85.08%)
- Value score: Not reported

### `rel_val_ev_sales_component_score_2`

Percentile rank (floating-point) for the EV/Sales component in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8508 (85.08%)
- Value score: Not reported

### `rel_val_ev_sales_component_score_3`

Percentile rank (floating-point) for the EV/Sales component of the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported

### `rel_val_ev_sales_component_score_31`

Percentile rank (floating-point) for EV/Sales component

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8452 (84.52%)
- Value score: Not reported

### `rel_val_global_rank_score`

Current overall Relative Valuation Model percentile rank (floating-point)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_global_rank_score_2`

Current global percentile rank (floating-point) in the overall Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_global_rank_score_3`

Current overall percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.992 (99.20%)
- Value score: Not reported

### `rel_val_global_rank_score_31`

Current percentile rank (floating-point) in the overall Relative Valuation Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `rel_val_industry_rank_score`

Percentile rank within industry for the relative valuation composite (floating point)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_industry_rank_score_2`

Industry percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_industry_rank_score_3`

Industry-relative percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9914 (99.14%)
- Value score: Not reported

### `rel_val_industry_rank_score_31`

Industry percentile rank (floating-point) in the Relative Valuation Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9884 (98.84%)
- Value score: Not reported

### `rel_val_p_book_component_score_2`

Percentile rank (floating-point) for the Price-to-Book (P/B) component within the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_p_book_component_score_3`

Percentile rank (floating-point) for the Price-to-Book component of the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.992 (99.20%)
- Value score: Not reported

### `rel_val_p_book_component_score_31`

Percentile rank (floating point) of the Price-to-Book component in the relative valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9897 (98.97%)
- Value score: Not reported

### `rel_val_p_book_component_score_3a`

Percentile rank (floating point) for the Price to Book component in the relative valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_p_cf_component_score`

Percentile rank (floating point) for the Price to Cash Flow component in the relative valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8508 (85.08%)
- Value score: Not reported

### `rel_val_p_cf_component_score_2`

Percentile rank (floating-point) for the Price/Cash Flow component in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8508 (85.08%)
- Value score: Not reported

### `rel_val_p_cf_component_score_3`

Percentile rank (floating-point) for the Price-to-Cash-Flow component of the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8581 (85.81%)
- Value score: Not reported

### `rel_val_p_cf_component_score_31`

Percentile rank (floating-point) for Price/Cash Flow component

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8449 (84.49%)
- Value score: Not reported

### `rel_val_pe_component_score`

Percentile rank (floating-point) for the Price-to-Earnings (P/E) component within the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_pe_component_score_2`

Percentile rank (floating point) for the Price to Earnings component in the relative valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_pe_component_score_3`

Percentile rank (floating-point) for the P/E component in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9928 (99.28%)
- Value score: Not reported

### `rel_val_pe_component_score_31`

Percentile rank (floating-point) for P/E component

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9908 (99.08%)
- Value score: Not reported

### `rel_val_region_rank_score`

Current regional percentile rank (floating-point) in the Relative Valuation Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_region_rank_score_3`

Current regional percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_region_rank_score_4`

Region-relative percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.992 (99.20%)
- Value score: Not reported

### `rel_val_region_rank_score_41`

Current regional percentile rank (floating-point) in the Relative Valuation Model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `rel_val_sector_rank_score`

Current sector-relative percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_sector_rank_score_2`

Sector percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `rel_val_sector_rank_score_3`

Sector-relative percentile rank (floating-point) in the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9916 (99.16%)
- Value score: Not reported

### `rel_val_sector_rank_score_31`

Sector percentile rank (floating-point) within the Relative Valuation model

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9892 (98.92%)
- Value score: Not reported

### `smartest_curr_fy_revenue`

StarMine SmartEstimate for current fiscal year revenue.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `smartest_growth_next_vs_this_year_revenue`

Growth rate of SmartEstimate for revenue from this fiscal year to next fiscal year.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `smartest_growth_this_vs_last_year_earnings_2`

Growth rate of SmartEstimate for earnings from last fiscal year to this fiscal year.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.981 (98.10%)
- Value score: Not reported

### `smartest_growth_this_vs_last_year_ebitda`

Growth rate of SmartEstimate for EBITDA from last fiscal year to this fiscal year.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.908 (90.80%)
- Value score: Not reported

### `smartest_next_qtr_earnings`

StarMine SmartEstimate for next quarter earnings.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `smest_f12m_earnings_2`

StarMine SmartEstimate of earnings for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9985 (99.85%)
- Value score: Not reported

### `smest_f12m_earnings_5`

SmartEstimate of earnings for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `smest_f12m_earnings_6`

StarMine SmartEstimate of earnings for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9868 (98.68%)
- Value score: Not reported

### `smest_f12m_ebitda`

SmartEstimate of EBITDA for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `smest_f12m_ebitda_2`

SmartEstimate of EBITDA for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9415 (94.15%)
- Value score: Not reported

### `smest_f12m_ebitda_5`

SmartEstimate of EBITDA for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9469 (94.69%)
- Value score: Not reported

### `smest_f12m_ebitda_6`

SmartEstimate of EBITDA for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9469 (94.69%)
- Value score: Not reported

### `smest_f12m_revenue`

SmartEstimate of revenue for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `smest_f12m_revenue_3`

SmartEstimate of revenue for the next 12 months (forward 12 months)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9969 (99.69%)
- Value score: Not reported

### `smest_f12m_revenue_4`

SmartEstimate of revenue for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9858 (98.58%)
- Value score: Not reported

### `smest_f12m_revenue_6`

SmartEstimate of revenue for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9858 (98.58%)
- Value score: Not reported

### `smest_fq1_earnings_2`

StarMine SmartEstimate of earnings for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9905 (99.05%)
- Value score: Not reported

### `smest_fq1_earnings_21`

SmartEstimate of earnings for the upcoming fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9905 (99.05%)
- Value score: Not reported

### `smest_fq1_earnings_5`

StarMine SmartEstimate of net earnings for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `smest_fq1_earnings_6`

StarMine SmartEstimate of earnings for fiscal quarter 1 (FQ1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9846 (98.46%)
- Value score: Not reported

### `smest_fq1_ebitda_2`

StarMine SmartEstimate for EBITDA for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9125 (91.25%)
- Value score: Not reported

### `smest_fq1_ebitda_3`

StarMine SmartEstimate of EBITDA for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9125 (91.25%)
- Value score: Not reported

### `smest_fq1_ebitda_4`

SmartEstimate for EBITDA for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `smest_fq1_ebitda_7`

StarMine SmartEstimate of EBITDA for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9349 (93.49%)
- Value score: Not reported

### `smest_fq1_revenue_2`

SmartEstimate of revenue for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `smest_fq1_revenue_3`

SmartEstimate of revenue for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9864 (98.64%)
- Value score: Not reported

### `smest_fq1_revenue_5`

SmartEstimate of revenue for the upcoming fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9822 (98.22%)
- Value score: Not reported

### `smest_fq1_revenue_7`

SmartEstimate of revenue for fiscal quarter 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9822 (98.22%)
- Value score: Not reported

### `smest_fq2_earnings`

StarMine SmartEstimate consensus for Fiscal Quarter 2 earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9896 (98.96%)
- Value score: Not reported

### `smest_fq2_earnings_4`

StarMine SmartEstimate of earnings for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `smest_fq2_earnings_7`

StarMine SmartEstimate consensus for fiscal quarter 2 earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9843 (98.43%)
- Value score: Not reported

### `smest_fq2_ebitda_2`

StarMine SmartEstimate for EBITDA for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `smest_fq2_ebitda_21`

StarMine SmartEstimate for EBITDA for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `smest_fq2_ebitda_3`

StarMine SmartEstimate for EBITDA for fiscal quarter 2 (FQ2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9339 (93.39%)
- Value score: Not reported

### `smest_fq2_ebitda_4`

StarMine SmartEstimate for EBITDA for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9339 (93.39%)
- Value score: Not reported

### `smest_fq2_revenue_2`

StarMine SmartEstimate for revenue for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `smest_fq2_revenue_3`

StarMine SmartEstimate for second fiscal quarter revenue per share.

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9845 (98.45%)
- Value score: Not reported

### `smest_fq2_revenue_4`

SmartEstimate for revenue in fiscal quarter 2 (FQ2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `smest_fq2_revenue_7`

SmartEstimate of revenue for fiscal quarter 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9814 (98.14%)
- Value score: Not reported

### `smest_fy1_earnings`

SmartEstimate of earnings for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `smest_fy1_earnings_3`

StarMine SmartEstimate of earnings for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9988 (99.88%)
- Value score: Not reported

### `smest_fy1_earnings_4`

StarMine SmartEstimate of earnings for FY1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `smest_fy1_earnings_5`

SmartEstimate of earnings for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9872 (98.72%)
- Value score: Not reported

### `smest_fy1_ebitda`

SmartEstimate of EBITDA for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9426 (94.26%)
- Value score: Not reported

### `smest_fy1_ebitda_2`

StarMine SmartEstimate of EBITDA for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9426 (94.26%)
- Value score: Not reported

### `smest_fy1_ebitda_4`

StarMine SmartEstimate of EBITDA for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `smest_fy1_ebitda_6`

SmartEstimate of EBITDA for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9474 (94.74%)
- Value score: Not reported

### `smest_fy1_revenue`

SmartEstimate of revenue for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `smest_fy1_revenue_3`

SmartEstimate of revenue for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `smest_fy1_revenue_4`

SmartEstimate of revenue for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9863 (98.63%)
- Value score: Not reported

### `smest_fy2_earnings_2`

SmartEstimate of earnings for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `smest_fy2_earnings_3`

StarMine SmartEstimate of earnings for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `smest_fy2_earnings_4`

StarMine SmartEstimate of earnings for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `smest_fy2_earnings_7`

SmartEstimate of earnings for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `smest_fy2_ebitda`

SmartEstimate of EBITDA for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9424 (94.24%)
- Value score: Not reported

### `smest_fy2_ebitda_2`

SmartEstimate of EBITDA for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9424 (94.24%)
- Value score: Not reported

### `smest_fy2_ebitda_4`

SmartEstimate of EBITDA for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `smest_fy2_ebitda_7`

SmartEstimate of EBITDA for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9473 (94.73%)
- Value score: Not reported

### `smest_fy2_revenue_2`

SmartEstimate of revenue for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `smest_fy2_revenue_21`

StarMine SmartEstimate of revenue for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9972 (99.72%)
- Value score: Not reported

### `smest_fy2_revenue_3`

SmartEstimate of revenue for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9861 (98.61%)
- Value score: Not reported

### `smest_fy2_revenue_5`

StarMine SmartEstimate of revenue for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9861 (98.61%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_earnings`

SmartEstimate growth in earnings comparing next year to this year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9849 (98.49%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_earnings_3`

SmartEstimate growth in earnings comparing next year to this year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9849 (98.49%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_earnings_5`

SmartEstimate growth comparing next fiscal year’s earnings to this fiscal year’s earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9739 (97.39%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_earnings_6`

SmartEstimate growth rate comparing next fiscal year’s earnings to this year’s earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9739 (97.39%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_ebitda`

SmartEstimate growth in EBITDA from this fiscal year to next fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9303 (93.03%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_ebitda_3`

SmartEstimate growth of EBITDA from this year to next year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9303 (93.03%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_ebitda_5`

SmartEstimate growth comparing next year to this year for EBITDA

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9394 (93.94%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_ebitda_6`

SmartEstimate projected EBITDA growth from this fiscal year to next fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9394 (93.94%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_revenue_2`

SmartEstimate growth rate of revenue comparing next fiscal year to this fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_revenue_4`

SmartEstimate growth ratio of revenue for next fiscal year compared to this fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `smest_growth_next_vs_this_yr_revenue_6`

SmartEstimate projected revenue growth from this fiscal year to next fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_earnings_2`

SmartEstimate growth comparing this year to last year for earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9677 (96.77%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_earnings_6`

SmartEstimate growth rate for earnings comparing this year to last year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9677 (96.77%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_ebitda_2`

SmartEstimate growth in EBITDA comparing this year to last year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.908 (90.80%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_ebitda_4`

SmartEstimate growth comparing this year’s EBITDA to last year’s EBITDA

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9241 (92.41%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_ebitda_5`

SmartEstimate-based growth rate of EBITDA from last year to this year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9241 (92.41%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_revenue`

SmartEstimate growth rate comparing this year’s revenue to last year’s revenue

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9928 (99.28%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_revenue_3`

SmartEstimate growth rate of revenue comparing this year to last year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9787 (97.87%)
- Value score: Not reported

### `smest_growth_this_vs_last_yr_revenue_7`

SmartEstimate growth rate comparing this year’s revenue to last year’s revenue

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9787 (97.87%)
- Value score: Not reported

### `smest_price_ratio_f12m_earnings`

Price-to-earnings ratio based on SmartEstimate for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9869 (98.69%)
- Value score: Not reported

### `smest_price_ratio_f12m_earnings_4`

SmartEstimate price-to-earnings ratio for the forward 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9764 (97.64%)
- Value score: Not reported

### `smest_price_ratio_f12m_earnings_7`

SmartEstimate price-to-earnings ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9764 (97.64%)
- Value score: Not reported

### `smest_price_ratio_f12m_ebitda_2`

Price-to-EBITDA ratio based on SmartEstimate for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9335 (93.35%)
- Value score: Not reported

### `smest_price_ratio_f12m_ebitda_21`

SmartEstimate price-to-EBITDA ratio projected for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9335 (93.35%)
- Value score: Not reported

### `smest_price_ratio_f12m_ebitda_4`

Price to EBITDA ratio for the next 12 months based on SmartEstimate

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9407 (94.07%)
- Value score: Not reported

### `smest_price_ratio_f12m_ebitda_7`

SmartEstimate price-to-EBITDA ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9407 (94.07%)
- Value score: Not reported

### `smest_price_ratio_f12m_revenue`

SmartEstimate price-to-revenue ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9962 (99.62%)
- Value score: Not reported

### `smest_price_ratio_f12m_revenue_5`

SmartEstimate price-to-revenue ratio for the next 12 months (F12M)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9847 (98.47%)
- Value score: Not reported

### `smest_price_ratio_f12m_revenue_6`

SmartEstimate-based price-to-revenue ratio for the next 12 months

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9847 (98.47%)
- Value score: Not reported

### `smest_price_ratio_fy1_earnings_2`

SmartEstimate price-to-earnings ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9851 (98.51%)
- Value score: Not reported

### `smest_price_ratio_fy1_earnings_3`

SmartEstimate price-to-earnings ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9851 (98.51%)
- Value score: Not reported

### `smest_price_ratio_fy1_earnings_4`

SmartEstimate price-to-earnings ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9739 (97.39%)
- Value score: Not reported

### `smest_price_ratio_fy1_earnings_7`

SmartEstimate price-to-earnings ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9739 (97.39%)
- Value score: Not reported

### `smest_price_ratio_fy1_ebitda_2`

SmartEstimate price to EBITDA ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9309 (93.09%)
- Value score: Not reported

### `smest_price_ratio_fy1_ebitda_4`

SmartEstimate price-to-EBITDA ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9309 (93.09%)
- Value score: Not reported

### `smest_price_ratio_fy1_ebitda_6`

SmartEstimate price-to-EBITDA ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9393 (93.93%)
- Value score: Not reported

### `smest_price_ratio_fy1_ebitda_7`

SmartEstimate price-to-EBITDA ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9393 (93.93%)
- Value score: Not reported

### `smest_price_ratio_fy1_revenue_2`

SmartEstimate price-to-revenue ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `smest_price_ratio_fy1_revenue_3`

SmartEstimate price-to-revenue ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `smest_price_ratio_fy1_revenue_4`

SmartEstimate-based price-to-revenue ratio for fiscal year 1 (FY1)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `smest_price_ratio_fy1_revenue_7`

SmartEstimate price-to-revenue ratio for fiscal year 1

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9841 (98.41%)
- Value score: Not reported

### `smest_price_ratio_fy2_earnings`

SmartEstimate price-to-earnings ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9885 (98.85%)
- Value score: Not reported

### `smest_price_ratio_fy2_earnings_3`

SmartEstimate price-to-earnings ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9885 (98.85%)
- Value score: Not reported

### `smest_price_ratio_fy2_earnings_4`

SmartEstimate-based price-to-earnings ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9771 (97.71%)
- Value score: Not reported

### `smest_price_ratio_fy2_earnings_7`

SmartEstimate price-to-earnings ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9771 (97.71%)
- Value score: Not reported

### `smest_price_ratio_fy2_ebitda_2`

SmartEstimate price-to-EBITDA ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9341 (93.41%)
- Value score: Not reported

### `smest_price_ratio_fy2_ebitda_3`

SmartEstimate price-to-EBITDA ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9341 (93.41%)
- Value score: Not reported

### `smest_price_ratio_fy2_ebitda_6`

SmartEstimate price-to-EBITDA ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9409 (94.09%)
- Value score: Not reported

### `smest_price_ratio_fy2_ebitda_7`

SmartEstimate price-to-EBITDA ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9409 (94.09%)
- Value score: Not reported

### `smest_price_ratio_fy2_revenue`

SmartEstimate price-to-revenue ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9959 (99.59%)
- Value score: Not reported

### `smest_price_ratio_fy2_revenue_3`

SmartEstimate price-to-revenue ratio for fiscal year 2 (FY2)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `smest_price_ratio_fy2_revenue_7`

SmartEstimate price-to-revenue ratio for fiscal year 2

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9842 (98.42%)
- Value score: Not reported

### `steady_state_annual_earnings_projection`

Year in which the company reaches steady-state earnings growth in the projection

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `steady_state_dividend_payout_ratio`

Assumed dividend payout rate at steady state

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `steady_state_earnings_growth_rate`

Assumed earnings growth rate at steady state

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9661 (96.61%)
- Value score: Not reported

### `surprise_pct_last_quarter_earnings_2`

Percentage earnings surprise reported for the most recent quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9881 (98.81%)
- Value score: Not reported

### `surprise_pct_last_quarter_earnings_3`

Actual percentage earnings surprise in the last reported quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9881 (98.81%)
- Value score: Not reported

### `surprise_pct_last_quarter_earnings_4`

Percentage surprise (actual minus estimated) in earnings for the most recent reported quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9837 (98.37%)
- Value score: Not reported

### `surprise_pct_last_quarter_earnings_6`

Percentage earnings surprise in the most recently reported quarter compared to estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9837 (98.37%)
- Value score: Not reported

### `surprise_pct_last_quarter_ebitda`

Percentage surprise (actual minus consensus) for last quarter EBITDA

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9027 (90.27%)
- Value score: Not reported

### `surprise_pct_last_quarter_ebitda_3`

Percentage surprise for last quarter EBITDA (actual minus predicted, scaled by predicted)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9027 (90.27%)
- Value score: Not reported

### `surprise_pct_last_quarter_ebitda_4`

Percentage surprise (actual minus estimated) for EBITDA in the most recent reported quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9269 (92.69%)
- Value score: Not reported

### `surprise_pct_last_quarter_ebitda_6`

Percentage surprise for last quarter EBITDA (actual minus expected)

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9269 (92.69%)
- Value score: Not reported

### `surprise_pct_last_quarter_revenue`

Percentage surprise in revenue for the last reported quarter compared to consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.982 (98.20%)
- Value score: Not reported

### `surprise_pct_last_quarter_revenue_2`

Actual percentage revenue surprise for the last quarter

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9852 (98.52%)
- Value score: Not reported

### `surprise_pct_last_quarter_revenue_21`

Percentage revenue surprise in the last reported quarter versus estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9852 (98.52%)
- Value score: Not reported

### `surprise_pct_last_quarter_revenue_7`

Actual revenue surprise percentage for the last reported quarter versus consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.982 (98.20%)
- Value score: Not reported

### `surprise_pct_last_year_earnings`

Percentage surprise in reported earnings for the most recent fiscal year compared to consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9959 (99.59%)
- Value score: Not reported

### `surprise_pct_last_year_earnings_2`

Percentage surprise in earnings reported for the last fiscal year versus consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9959 (99.59%)
- Value score: Not reported

### `surprise_pct_last_year_earnings_3`

Percentage surprise in earnings for the last fiscal year reported compared to consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9808 (98.08%)
- Value score: Not reported

### `surprise_pct_last_year_earnings_6`

Percentage surprise in earnings for the last fiscal year relative to consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9808 (98.08%)
- Value score: Not reported

### `surprise_pct_last_year_ebitda`

Percentage EBITDA surprise for the last fiscal year relative to estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9269 (92.69%)
- Value score: Not reported

### `surprise_pct_last_year_ebitda_2`

Percentage surprise in EBITDA for the last fiscal year relative to prior estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9322 (93.22%)
- Value score: Not reported

### `surprise_pct_last_year_ebitda_2a`

Percentage surprise in EBITDA for the last year compared to estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9269 (92.69%)
- Value score: Not reported

### `surprise_pct_last_year_ebitda_6`

Percentage EBITDA surprise in the last fiscal year relative to estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9322 (93.22%)
- Value score: Not reported

### `surprise_pct_last_year_revenue`

Percentage surprise of last year’s revenue versus consensus estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9949 (99.49%)
- Value score: Not reported

### `surprise_pct_last_year_revenue_2`

Percentage surprise in revenue for the last fiscal year versus consensus estimates

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9949 (99.49%)
- Value score: Not reported

### `surprise_pct_last_year_revenue_4`

Percentage surprise in revenue for the last year actual versus estimated

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9805 (98.05%)
- Value score: Not reported

### `surprise_pct_last_year_revenue_6`

Percentage surprise in last fiscal year’s reported revenue versus consensus

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9805 (98.05%)
- Value score: Not reported

### `trailing_4_quarter_pe`

Model’s price-to-earnings ratio based on trailing four quarters

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9684 (96.84%)
- Value score: Not reported

### `trailing_4_quarter_pe_7`

Price-to-earnings ratio based on the trailing four quarters

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9618 (96.18%)
- Value score: Not reported

### `trailing_4q_pe_ratio`

Price-to-earnings ratio based on the trailing four quarters of earnings

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9684 (96.84%)
- Value score: Not reported

### `trailing_pe_last_4q`

Model’s trailing four quarters price-to-earnings ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9618 (96.18%)
- Value score: Not reported

### `trailing_pe_last_fiscal_year_2`

Price-to-Earnings ratio for the last fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.966 (96.60%)
- Value score: Not reported

### `trailing_pe_last_fiscal_year_6`

Price-to-earnings ratio for the last completed fiscal year

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.966 (96.60%)
- Value score: Not reported

### `warranted_forward_pe_ratio`

Warranted forward 12-month price-to-earnings ratio

- Field type: `MATRIX`
- Dataset: `predictive_starmine` (Predictive Analyst-Company Signal Set)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.966 (96.60%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

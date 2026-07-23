---
dataset_id: "other685"
dataset_name: "Enhanced Financial Indicators"
category: "Other"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 72
generated_at: "2026-07-23T17:01:13+08:00"
---

# Enhanced Financial Indicators (`other685`) data fields

**Category:** Other

This dataset combines the StarMine Earnings Quality (EQ) and Analyst Revisions Model (ARM), providing a comprehensive, quantitative assessment of both the sustainability of company earnings and the direction and magnitude of analyst estimate revisions. The EQ model ranks stocks based on the reliability and persistence of reported earnings, using factors such as accruals, cash flow, and operating efficiency. The ARM model tracks changes in analyst earnings estimates, recommendations, and predicted surprises, leveraging proprietary SmartEstimate technology to improve accuracy. Together, these models offer percentile-based scores and subcomponents that help identify stocks with high-quality earnings and positive analyst sentiment—factors that have been shown to predict future price movements. The dataset is global in scope, sector-neutral, and includes detailed ranking, revision, and valuation metrics, making it a powerful tool for forecasting returns and constructing alpha-generating strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 72
- Users: 42
- Alphas generated: 56
- Coverage: 0.7225 (72.25%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `blended_growth_rate_industry_percentile`

Percentile ranking of the blended SmartEstimate growth rate compared to industry-region peers.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9208 (92.08%)
- Value score: Not reported

### `blended_growth_rate_sector_percentile`

Percentile ranking of the blended SmartEstimate growth rate compared to sector-region peers.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9208 (92.08%)
- Value score: Not reported

### `blended_growth_rate_smartest`

Average of expected SmartEstimate earnings growth rates from last year to this year, this year to next year, and long-term growth rate.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9207 (92.07%)
- Value score: Not reported

### `diff_current_vs_hist_pe_ratio`

Current P/E minus the median historical P/E (positive means above history)

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `diff_current_vs_hist_price_ratio_earnings`

Current P/E minus the median historical forward 12-month P/E

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `earnings_yield_industry_percentile_fy1`

Percentile rank versus industry peers (0–100) of earnings-to-price yield (E/P) for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `earnings_yield_sector_percentile_fy1`

Percentile rank versus sector peers (0–100) of earnings-to-price yield (E/P) for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `earnings_yield_smartest_fy1`

Earnings yield (E/P) using FY1 SmartEstimate, expressed as a percentage

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported

### `eps_forecast_current_fiscal_year`

Forecasted earnings per share for the current fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.471 (47.10%)
- Value score: Not reported

### `eps_forecast_next_fiscal_year`

Forecasted earnings per share for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.471 (47.10%)
- Value score: Not reported

### `forward_pe_ratio_mean_fy1`

Forward price-to-earnings ratio using mean analyst estimates for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `forward_pe_ratio_smartest_fy1`

Forward price-to-earnings ratio based on SmartEstimate for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported

### `growth_next_year_industry_percentile_earnings`

Percentile ranking of SmartEstimate earnings growth from this year to next year compared to industry-region peers.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9901 (99.01%)
- Value score: Not reported

### `growth_next_year_sector_percentile_earnings`

Percentile ranking of SmartEstimate earnings growth from this year to next year compared to sector-region peers.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9677 (96.77%)
- Value score: Not reported

### `growth_this_year_industry_percentile_earnings`

Percentile ranking of SmartEstimate earnings growth from last year to this year compared to industry-region peers.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8925 (89.25%)
- Value score: Not reported

### `growth_this_year_sector_percentile_earnings`

Percentile ranking of SmartEstimate earnings growth from last year to this year compared to sector-region peers.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9677 (96.77%)
- Value score: Not reported

### `mean_estimate_price_ratio_fy1`

Price-to-earnings ratio for Fiscal Year 1 based on mean analyst earnings estimates

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9951 (99.51%)
- Value score: Not reported

### `median_forward_12m_pe_ratio_hist`

Median of the company’s historical forward 12-month P/E ratio; baseline for comparing current P/E to history

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8898 (88.98%)
- Value score: Not reported

### `median_forward_12m_price_ratio_earnings_hist`

Median of the company’s historical forward 12-month price-to-earnings ratio

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8974 (89.74%)
- Value score: Not reported

### `oth685_02v`

Discontinued operations amount reported for the last quarter

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.4625 (46.25%)
- Value score: Not reported

### `oth685_03v`

A quantitative metric representing a specific financial or operational attribute used in company analysis.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.6772 (67.72%)
- Value score: Not reported

### `oth685_11v`

Price to cash flow from operations ratio (Price/CFO)

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.6868 (68.68%)
- Value score: Not reported

### `oth685_12v`

Quarter-over-quarter percent change in discontinued operations

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.424 (42.40%)
- Value score: Not reported

### `oth685_15v`

A calculated indicator summarizing a particular financial or operational property of a company.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.5281 (52.81%)
- Value score: Not reported

### `oth685_1yf_5145h`

A financial metric or ratio relevant to company analysis, calculated for the upcoming fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6348 (63.48%)
- Value score: Not reported

### `oth685_21v`

Price to free cash flow ratio (Price/FCF)

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6888 (68.88%)
- Value score: Not reported

### `oth685_2_igaigr`

The change in a company's asset base over a defined recent period.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.595 (59.50%)
- Value score: Not reported

### `oth685_3_igaigr`

The rate of asset growth for a company, calculated over a defined time frame.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5679 (56.79%)
- Value score: Not reported

### `oth685_4_igaigr`

The percentage increase in a company's assets over a specific period.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.5373 (53.73%)
- Value score: Not reported

### `oth685_5_igaigr`

The asset growth rate for a company, measured over a particular interval.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5108 (51.08%)
- Value score: Not reported

### `oth685_63v`

Quarter-over-quarter percent change in diluted EPS from discontinued operations and extraordinary items

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4687 (46.87%)
- Value score: Not reported

### `oth685_72v`

Quarter-over-quarter change in dividends per share (absolute)

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5814 (58.14%)
- Value score: Not reported

### `oth685_81v`

Free cash flow yield based on enterprise value (FCF/EV, percent)

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.6923 (69.23%)
- Value score: Not reported

### `oth685_82v`

Quarter-over-quarter percent change in dividends per share

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.3836 (38.36%)
- Value score: Not reported

### `oth685_91v`

Operating cash flow yield based on enterprise value (CFO/EV, percent)

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.6815 (68.15%)
- Value score: Not reported

### `oth685_92v`

Average historical EPS growth rate over the past 5 years

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.6757 (67.57%)
- Value score: Not reported

### `oth685_cfroi_3`

The cash-based return on invested capital for a company, measured over a specific period.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5939 (59.39%)
- Value score: Not reported

### `oth685_cfroi_4`

The cash-based return on invested capital for a company, measured over a four-year period.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5654 (56.54%)
- Value score: Not reported

### `oth685_cfroi_5`

The cash-based return on invested capital for a company, measured over a five-year period.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5354 (53.54%)
- Value score: Not reported

### `oth685_cfroitrn`

The trend or change in a company's cash flow return on investment over time.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5695 (56.95%)
- Value score: Not reported

### `oth685_cfsurq0`

The cash flow generated by a company during the most recent quarter.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6322 (63.22%)
- Value score: Not reported

### `oth685_coverage`

Data coverage percentage.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5604 (56.04%)
- Value score: Not reported

### `oth685_econaccumdep`

Economic Accumulated Depreciation.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6295 (62.95%)
- Value score: Not reported

### `oth685_entwdrat`

Enterprise Value to Working Capital Ratio.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5863 (58.63%)
- Value score: Not reported

### `oth685_epsgrow5`

The average annual growth rate of earnings per share over the past five years.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3608 (36.08%)
- Value score: Not reported

### `oth685_epssurpq`

Earnings Per Share (EPS) surprise (quarterly).

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6321 (63.21%)
- Value score: Not reported

### `oth685_invgrow5`

The average annual growth rate of a company's investments over the past five years.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5608 (56.08%)
- Value score: Not reported

### `oth685_leveragemkt`

Market Leverage.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5863 (58.63%)
- Value score: Not reported

### `oth685_lvtkmvni`

The total market value of a company's investments or assets.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.4802 (48.02%)
- Value score: Not reported

### `oth685_mktinv`

Market Investment.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.4395 (43.95%)
- Value score: Not reported

### `oth685_prc_sale`

Price to Sales ratio.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5993 (59.93%)
- Value score: Not reported

### `oth685_rgdani_s`

Regression Adjusted Net Income.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.5474 (54.74%)
- Value score: Not reported

### `oth685_roitran1`

A measure of the shift in a company's return on investment during a particular period.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6238 (62.38%)
- Value score: Not reported

### `oth685_roitran2`

A calculated change in return on investment for a company over a specified period.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6257 (62.57%)
- Value score: Not reported

### `oth685_roitrn_1`

The change in return on investment for a company over a specific time frame.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.5253 (52.53%)
- Value score: Not reported

### `oth685_roitrn_2`

The variation in return on investment for a company across a defined interval.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.5024 (50.24%)
- Value score: Not reported

### `oth685_s_fcf_p`

Sales to Free Cash Flow per share.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5641 (56.41%)
- Value score: Not reported

### `oth685_vol_his_30d_call`

The historical volatility of a company's stock price over the past 30 days, based on call option data.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.6196 (61.96%)
- Value score: Not reported

### `oth685_wd_ratio`

Working Capital Ratio.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5863 (58.63%)
- Value score: Not reported

### `pe_ratio_last_fiscal_year`

Price-to-earnings ratio for the last fiscal year (StarMine model)

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9182 (91.82%)
- Value score: Not reported

### `pe_ratio_trailing_4q`

Price-to-earnings ratio based on the trailing four reported quarters

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9952 (99.52%)
- Value score: Not reported

### `peg_ratio_industry_percentile_smartest_f12m`

Company’s PEG percentile rank versus industry peers (0–100), using SmartEstimate growth and forward 12-month P/E

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8453 (84.53%)
- Value score: Not reported

### `peg_ratio_mean_fy1`

Price/earnings-to-growth ratio using the mean analyst estimate for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8454 (84.54%)
- Value score: Not reported

### `peg_ratio_sector_percentile_smartest_f12m`

Percentile ranking of the SmartEstimate price/earnings-to-growth ratio compared to sector-region peers for the forward 12 months.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9068 (90.68%)
- Value score: Not reported

### `peg_ratio_smartest_fy1`

Price/earnings-to-growth ratio using the SmartEstimate for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8452 (84.52%)
- Value score: Not reported

### `price_to_smartest_ratio_fy1_earnings`

Price-to-earnings ratio for Fiscal Year 1 based on StarMine SmartEstimate

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9903 (99.03%)
- Value score: Not reported

### `smartest_growth_f12m_vs_t12m_earnings`

Growth rate comparing SmartEstimate for the forward 12 months to actual reported earnings for the trailing 12 months.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8324 (83.24%)
- Value score: Not reported

### `smartest_growth_next_vs_this_year_earnings`

SmartEstimate earnings growth rate comparing next year to this year

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9677 (96.77%)
- Value score: Not reported

### `smartest_growth_this_vs_last_year_earnings`

SmartEstimate earnings growth rate comparing this year to last year

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8868 (88.68%)
- Value score: Not reported

### `yield_industry_percentile_fy1_earnings`

Percentile ranking of a stock's yield compared to industry-region peers for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9948 (99.48%)
- Value score: Not reported

### `yield_sector_percentile_fy1_earnings`

Percentile ranking of a stock's yield compared to sector-region peers for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9947 (99.47%)
- Value score: Not reported

### `yield_smartest_fy1_earnings`

SmartEstimate for the selected earnings measure divided by price or market cap for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `other685` (Enhanced Financial Indicators)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9963 (99.63%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

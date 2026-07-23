---
dataset_id: "sustainable_profit"
dataset_name: "Sustainable Profitability Factor Library"
category: "Other"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 122
generated_at: "2026-07-24T00:32:15+08:00"
---

# Sustainable Profitability Factor Library (`sustainable_profit`) data fields

**Category:** Other

This dataset provides a comprehensive suite of accounting-based factors designed to systematically analyze firm fundamentals and operating profiles. By remapping financial statements to separate operating, financial, and nonoperating activities, it offers low-correlated metrics such as recurring and transitory income, operating asset turnover, financial leverage, and forensic accounting signals. These factors enable investors to assess the quality, sustainability, and stability of company earnings, identify abnormal or aggressive accounting practices, and construct diversified portfolios with reduced turnover. The dataset is particularly useful for predicting price movements by highlighting trends in profitability, asset utilization, and capital structure, supporting both active management and quantitative investment strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 122
- Users: 2
- Alphas generated: 2
- Coverage: 0.6172 (61.72%)
- Value score: 7

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `cash_flow_return_noa_change`

Year-over-year change in cash-flow return on net operating assets (CFO divided by NOA), percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `cash_flow_return_on_noa`

Cash flow from operating activities divided by Net Operating Assets (TTM ratio)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `cash_flow_return_on_operating_assets`

Cash flow from operating activities divided by operating assets, ratio (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6464 (64.64%)
- Value score: Not reported

### `cash_flow_return_on_operating_assets_change`

Year-over-year change in Cash flow from operations divided by Operating Assets, percentage points

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.599 (59.90%)
- Value score: Not reported

### `cash_flow_to_debt_ratio`

Operating cash flow divided by adjusted debt (CFO to debt), ratio, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6054 (60.54%)
- Value score: Not reported

### `cash_flow_to_operating_liabilities`

Operating cash flow divided by operating liabilities (CFO / OL), ratio (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6456 (64.56%)
- Value score: Not reported

### `external_funding_noa_change`

Year-over-year change in External Financing divided by Net Operating Assets, percent YoY (level change)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `external_funding_of_noa`

External financing divided by Net Operating Assets (External Finance / NOA), ratio (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `financial_assets_as_percent_total_assets`

Financial assets as a percent of total assets (point-in-time)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6481 (64.81%)
- Value score: Not reported

### `financial_assets_growth_rate`

Year-over-year growth rate of financial assets, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.522 (52.20%)
- Value score: Not reported

### `financial_assets_per_share_growth`

Year-over-year growth in Financial Assets per Share, percent YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5219 (52.19%)
- Value score: Not reported

### `financial_expense_coverage_ratio`

(NOPAT + Non-operating income) divided by net financial expense, ratio (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5995 (59.95%)
- Value score: Not reported

### `financial_leverage_impact_on_returns`

Net Nonoperating Asset / Equity

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6182 (61.82%)
- Value score: Not reported

### `financial_return_spread`

Operating RNOA minus Net Borrowing Cost, percentage points (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6182 (61.82%)
- Value score: Not reported

### `gross_profitability_net_operating_assets`

Gross Profit divided by Net Operating Assets (TTM ratio)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `gross_profitability_noa_change`

Year-over-year change in gross profit divided by net operating assets, percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `gross_profitability_oa_change`

Year-over-year change in Gross Profit divided by Operating Assets (change in GP/OA), percent YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.599 (59.90%)
- Value score: Not reported

### `gross_profitability_operating_assets`

Gross Profit divided by Operating Assets (GP/OA), ratio, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6464 (64.64%)
- Value score: Not reported

### `long_term_debt_to_net_capital`

Long-term debt divided by net capital, ratio

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `long_term_debt_to_net_capital_change`

Year-over-year change in Long-term Debt divided by Net Capital, percent YoY (level change)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `mean_nonoperating_income_to_sales_change`

Year-over-year change in Average Non-operating Income / Average Revenue (ratio), YoY change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6256 (62.56%)
- Value score: Not reported

### `mean_nonoperating_income_to_sales_ratio`

Average non-operating income divided by average revenue (ratio)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6325 (63.25%)
- Value score: Not reported

### `mean_transitory_income_to_sales_change`

Year-over-year change in Average Transitory Income divided by Revenue (level change in the ratio), percentage points YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5974 (59.74%)
- Value score: Not reported

### `mean_transitory_income_to_sales_ratio`

Average transitory income divided by average revenue (transitory-income-to-sales ratio), unitless ratio (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6113 (61.13%)
- Value score: Not reported

### `negative_nonoperating_income_frequency`

Trailing frequency (percent of fiscal quarters) with negative non-operating income

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6493 (64.93%)
- Value score: Not reported

### `negative_nopat_frequency`

Percentage or fraction of periods with negative NOPAT (frequency of NOPAT < 0)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6493 (64.93%)
- Value score: Not reported

### `negative_recurring_income_frequency`

Trailing frequency (percent of fiscal quarters) with negative recurring income

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6493 (64.93%)
- Value score: Not reported

### `negative_transitory_income_frequency`

Percentage of periods with negative transitory income (frequency of negative transitory income), percent or fraction

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6493 (64.93%)
- Value score: Not reported

### `net_borrowing_cost_ratio`

Net financial expense divided by net debt (net borrowing cost), trailing 12 months

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.647 (64.70%)
- Value score: Not reported

### `net_capital_growth_rate`

Year-over-year growth in net capital, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5993 (59.93%)
- Value score: Not reported

### `net_capital_per_share_growth`

Year-over-year growth in net capital per share, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.599 (59.90%)
- Value score: Not reported

### `net_debt_to_equity_change`

YoY Change in Net Debt / Equity

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6017 (60.17%)
- Value score: Not reported

### `net_debt_to_equity_ratio`

Net Debt divided by Shareholders’ Equity, ratio

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.648 (64.80%)
- Value score: Not reported

### `net_financial_assets_growth_rate`

Year-over-year growth in Net Financial Expenses, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6167 (61.67%)
- Value score: Not reported

### `net_financial_assets_percent`

Net Financial Expense / Recurring Income

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6244 (62.44%)
- Value score: Not reported

### `net_financial_assets_percent_change`

Year-over-year change in net financial expense as a percent of recurring income, percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6069 (60.69%)
- Value score: Not reported

### `net_nonoperating_asset_growth`

Year-over-year growth rate of net non-operating assets, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6452 (64.52%)
- Value score: Not reported

### `net_nonoperating_assets_per_share_growth`

Year-over-year growth in net non-operating assets per share, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6396 (63.96%)
- Value score: Not reported

### `net_nonoperating_assets_percent`

Net Nonoperating Assets as a percent of Total Assets, percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6491 (64.91%)
- Value score: Not reported

### `net_nonoperating_net_assets`

Return on Net Non-operating Assets (Non-operating income / Avg Net Non-operating assets), percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6487 (64.87%)
- Value score: Not reported

### `net_nonoperating_net_assets_change`

Year-over-year change in Return on Net Non-operating Assets (Non-operating Income divided by Net Non-operating Assets), percentage points YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6449 (64.49%)
- Value score: Not reported

### `net_operating_assets_growth_rate`

Year-over-year growth in Net Operating Assets, percent YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `net_operating_assets_per_share_growth`

Year-over-year growth in Net Operating Assets per share, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.599 (59.90%)
- Value score: Not reported

### `net_operating_assets_percent`

Net Operating Assets as a percent of Total Assets (point-in-time)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `net_operating_assets_to_cogs_ratio`

NOA / COGS

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6274 (62.74%)
- Value score: Not reported

### `net_operating_profit_growth_rate`

Year-over-year growth in NOPAT, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6039 (60.39%)
- Value score: Not reported

### `net_operating_profit_margin_percent`

NOPAT divided by Recurring Income, percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `new_debt_to_net_capital`

Net debt divided by net capital, ratio

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `new_debt_to_net_capital_change`

YoY Change in Net Debt / Net Capital

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `nonoperating_activities_impact`

Non-operating effect on profitability = Non-operating leverage × Non-operating spread (ratio/percent, TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6192 (61.92%)
- Value score: Not reported

### `nonoperating_activities_scale`

Net Debt to Equity X Financial Spread

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6491 (64.91%)
- Value score: Not reported

### `nonoperating_asset_growth_rate`

Year-over-year growth rate of non-operating assets, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6426 (64.26%)
- Value score: Not reported

### `nonoperating_assets_as_percent_total_assets`

Non-operating assets as a percentage of total assets, percent (point-in-time)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6491 (64.91%)
- Value score: Not reported

### `nonoperating_assets_per_share_growth`

Year-over-year growth in Nonoperating Assets per Share, percent YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.637 (63.70%)
- Value score: Not reported

### `nonoperating_assets_percent`

Non-operating income as a percent of recurring income (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6244 (62.44%)
- Value score: Not reported

### `nonoperating_assets_percent_change`

Year-over-year change in Non-operating Income divided by Recurring Income, percentage points YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6069 (60.69%)
- Value score: Not reported

### `nonoperating_income_growth_rate`

Year-over-year growth in non-operating income, percent (YoY)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6342 (63.42%)
- Value score: Not reported

### `nonoperating_liabilities_growth_rate`

YoY Growth in Net Operating Liabilities

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.635 (63.50%)
- Value score: Not reported

### `nonoperating_liabilities_per_share_growth`

YoY Growth in Net Operating Liabilities per Share

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6295 (62.95%)
- Value score: Not reported

### `nonoperating_return_spread`

Non-operating spread = RNNA minus Operating RNOA, percentage points (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6192 (61.92%)
- Value score: Not reported

### `nopat_as_percent_change`

YoY Change in NOPAT / Recurring Income

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6038 (60.38%)
- Value score: Not reported

### `nopat_margin_change`

Year-over-year change in NOPAT margin (NOPAT divided by Revenue), percentage points YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6025 (60.25%)
- Value score: Not reported

### `nopat_per_share_growth`

Year-over-year growth in NOPAT per share, percent (YoY)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6008 (60.08%)
- Value score: Not reported

### `nopat_profit_margin`

NOPAT margin, computed as NOPAT divided by Revenue, percent, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6199 (61.99%)
- Value score: Not reported

### `operating_asset_turnover_change`

YoY Change in Revenue / Operating Assets

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.599 (59.90%)
- Value score: Not reported

### `operating_asset_turnover_next_year`

Revenue

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6403 (64.03%)
- Value score: Not reported

### `operating_asset_turnover_next_year_change`

Year-over-year change in forward (next fiscal year, FY1) revenue, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5928 (59.28%)
- Value score: Not reported

### `operating_asset_turnover_ratio`

Revenue divided by average operating assets (operating asset turnover), trailing 12 months

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6464 (64.64%)
- Value score: Not reported

### `operating_assets_as_percent_total_assets`

Operating assets as a percentage of total assets, percent (point-in-time)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `operating_assets_growth_rate`

Year-over-year growth rate of operating assets, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `operating_assets_per_share_growth`

Year-over-year growth in Operating Assets per Share, percent YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5989 (59.89%)
- Value score: Not reported

### `operating_assets_return_relative_volatility`

Relative volatility of ROOA = [SD(ROOA) / ABS(mean(ROOA))] divided by CFROA_VOL, unitless ratio

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6368 (63.68%)
- Value score: Not reported

### `operating_assets_to_cogs_ratio`

Operating assets divided by cost of goods sold (OA/COGS), ratio (TTM if applied)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6274 (62.74%)
- Value score: Not reported

### `operating_creditor_funding_ratio`

Operating credit ratio defined as 1 minus the Operating Funding Ratio, ratio (TTM or most recent)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6464 (64.64%)
- Value score: Not reported

### `operating_funding_ratio`

Operating funding ratio (net operating assets divided by operating assets), ratio

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6464 (64.64%)
- Value score: Not reported

### `operating_liabilities_growth_rate`

Year-over-year growth in operating liabilities, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6426 (64.26%)
- Value score: Not reported

### `operating_liabilities_per_share_growth`

Year-over-year growth in operating liabilities per share, percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6369 (63.69%)
- Value score: Not reported

### `operating_return_on_assets_change`

Year-over-year change in operating ROA (NOPAT / Total assets), percentage points (YoY)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6038 (60.38%)
- Value score: Not reported

### `operating_return_on_assets_ratio`

Operating ROA = NOPAT divided by Total Assets, percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `operating_return_on_assets_volatility`

Standardized volatility of Operating ROA, computed as sample SD(Operating ROA) divided by ABS(mean(Operating ROA)), unitless

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6094 (60.94%)
- Value score: Not reported

### `operating_return_on_equity`

Operating return on equity, computed as NOPAT divided by Total Equity, percent, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `operating_return_on_equity_change`

Year-over-year change in operating ROE (NOPAT / Total equity), percentage points (YoY)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6037 (60.37%)
- Value score: Not reported

### `operating_return_on_invested_assets`

Net Income / Net Operating Assets

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `operating_return_on_invested_capital`

Operating return on invested capital, computed as NOPAT divided by Invested Capital, percent, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `operating_return_on_invested_capital_change`

Year-over-year change in operating ROIC (NOPAT divided by invested capital), percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6038 (60.38%)
- Value score: Not reported

### `operating_return_on_net_capital`

Operating return on net capital = NOPAT / (Net operating assets + Net nonoperating assets), percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6193 (61.93%)
- Value score: Not reported

### `operating_return_on_noa`

Operating return on net operating assets, computed as NOPAT divided by average Net Operating Assets, percent, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6193 (61.93%)
- Value score: Not reported

### `operating_return_on_noa_change`

Year-over-year change in Operating RNOA (NOPAT divided by Net Operating Assets), percentage points YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5775 (57.75%)
- Value score: Not reported

### `operating_return_on_noncore_change`

Year-over-year change in operating return on net capital (NOPAT divided by net capital), percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5775 (57.75%)
- Value score: Not reported

### `operating_return_on_operating_assets`

Net operating profit after tax divided by operating assets (operating ROOA), percent, trailing 12 months

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6192 (61.92%)
- Value score: Not reported

### `operating_return_on_operating_assets_change`

Year-over-year change in NOPAT divided by Operating Assets (Operating ROOA), percentage points

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5773 (57.73%)
- Value score: Not reported

### `operating_roa_relative_volatility`

Relative volatility of Operating ROA = SOPA_OPER_ROA_VOL / CFROA_VOL, unitless

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6039 (60.39%)
- Value score: Not reported

### `operating_roe_volatility`

Volatility of operating ROE: standard deviation divided by absolute mean, unitless ratio over a trailing window

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6089 (60.89%)
- Value score: Not reported

### `operating_rooa_relative_volatility_2`

[SD(Operating ROOA) / ABS(mean(Operating ROOA))] divided by CFROA_VOL, unitless

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6072 (60.72%)
- Value score: Not reported

### `recurring_income_growth_rate`

Year-over-year growth in recurring income (aggregate, not per share), percent

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6039 (60.39%)
- Value score: Not reported

### `recurring_income_per_share_growth`

Year-over-year growth in Recurring Income per Share, percent YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6008 (60.08%)
- Value score: Not reported

### `recurring_profit_margin`

Recurring income margin (recurring income divided by revenue), percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6199 (61.99%)
- Value score: Not reported

### `recurring_profit_margin_change`

Year-over-year change in recurring income margin (recurring income divided by revenue), percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6025 (60.25%)
- Value score: Not reported

### `recurring_return_on_assets`

Recurring income divided by total assets (recurring ROA), percent, trailing 12 months

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `recurring_return_on_assets_change`

Year-over-year change in recurring ROA (Recurring income / Total assets), percentage points (YoY)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6038 (60.38%)
- Value score: Not reported

### `recurring_return_on_assets_relative_volatility`

Relative volatility of recurring ROA = SOPA_RECUR_ROA_VOL divided by CFROA_VOL, unitless ratio

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6039 (60.39%)
- Value score: Not reported

### `recurring_return_on_equity`

Recurring income divided by total equity (recurring ROE), percent, trailing 12 months

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `recurring_return_on_equity_change`

Year-over-year change in recurring ROE (Recurring income / Total equity), percentage points (YoY)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6037 (60.37%)
- Value score: Not reported

### `recurring_return_on_invested_capital`

Recurring income return on invested capital, computed as Recurring Income divided by Invested Capital, percent, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `recurring_return_on_invested_capital_change`

Year-over-year change in Recurring Return on Invested Capital, percentage points

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6038 (60.38%)
- Value score: Not reported

### `recurring_return_on_noa`

Recurring return on net operating assets (Recurring operating income / Avg NOA), percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6193 (61.93%)
- Value score: Not reported

### `recurring_return_on_noncore_capital`

Recurring return on net capital (recurring income divided by net capital), percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6193 (61.93%)
- Value score: Not reported

### `recurring_return_on_noncore_capital_change`

Year-over-year change in recurring return on net capital (RONC), percentage points (YoY)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5775 (57.75%)
- Value score: Not reported

### `recurring_return_on_operating_assets`

Recurring return on operating assets, computed as Recurring Income divided by average Operating Assets, percent, TTM

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6192 (61.92%)
- Value score: Not reported

### `recurring_return_on_operating_assets_change`

Year-over-year change in recurring return on net operating assets (recurring income divided by NOA), percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5775 (57.75%)
- Value score: Not reported

### `recurring_roa_volatility`

Relative volatility of recurring ROA = SD(Recurring ROA) / ABS(mean(Recurring ROA)), unitless

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6094 (60.94%)
- Value score: Not reported

### `recurring_roe_volatility`

Volatility of recurring ROE: standard deviation divided by absolute mean, unitless ratio over a trailing window

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6089 (60.89%)
- Value score: Not reported

### `recurring_rooa_relative_volatility`

[SD(Recurring ROOA) / ABS(mean(Recurring ROOA))] divided by CFROA_VOL, unitless

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6073 (60.73%)
- Value score: Not reported

### `recurring_rooa_yearly_change`

Year-over-year change in recurring income divided by operating assets (recurring ROOA), percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5773 (57.73%)
- Value score: Not reported

### `return_on_net_operating_assets_change`

Year-over-year change in Return on Net Operating Assets (Net income / NOA), percentage points

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `return_on_noncore_capital`

Net income / (Net operating asset + Net nonoperating asset)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6465 (64.65%)
- Value score: Not reported

### `return_on_noncore_capital_change`

Year-over-year change in Return on Net Capital (Net Income divided by Net Capital), percentage points YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5992 (59.92%)
- Value score: Not reported

### `return_on_operating_assets`

Net income / Operating Assets

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6464 (64.64%)
- Value score: Not reported

### `return_on_operating_assets_change`

YoY Change in Net Income / Operating Assets

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.599 (59.90%)
- Value score: Not reported

### `transitory_income_growth_rate`

Year-over-year growth in Transitory Income, percent YoY

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5633 (56.33%)
- Value score: Not reported

### `transitory_return_on_equity`

Transitory income divided by Total Equity, percent (TTM)

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6212 (62.12%)
- Value score: Not reported

### `transitory_return_on_equity_change`

Year-over-year change in transitory return on equity (transitory income divided by total equity), percentage-point change

- Field type: `VECTOR`
- Dataset: `sustainable_profit` (Sustainable Profitability Factor Library)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6037 (60.37%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

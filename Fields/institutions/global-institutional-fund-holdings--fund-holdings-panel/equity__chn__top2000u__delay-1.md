---
dataset_id: "fund_holdings_panel"
dataset_name: "Global Institutional Fund Holdings"
category: "Institutions"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 6
generated_at: "2026-12-25T12:21:37+08:00"
---

# Global Institutional Fund Holdings (`fund_holdings_panel`) data fields

**Category:** Institutions

This dataset provides daily, account-level insights into the holdings and transactions of major institutional investors, including mutual funds, ETFs, asset managers, pension funds, and insurance companies. It features detailed tables on daily trades, holdings, and the size of the investment account panel, with metrics such as conviction holdings, boundary trades, significant transactions, and concentration measures. By tracking changes in institutional ownership, trade activity, and portfolio concentration, the dataset enables users to identify shifts in market sentiment, detect accumulation or liquidation trends, and assess the impact of large fund movements on individual securities. These insights are valuable for predicting price movements, understanding liquidity dynamics, and generating alpha through analysis of institutional behavior.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 6
- Users: 37
- Alphas generated: 85
- Coverage: 0.2629 (26.29%)
- Value score: 4

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `herfindahl_index_holdings`

Herfindahl-Hirschman Index of holdings concentration based on account weights

- Field type: `VECTOR`
- Dataset: `fund_holdings_panel` (Global Institutional Fund Holdings)
- Category: Institutions
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 31
- Coverage: 0.2629 (26.29%)
- Value score: Not reported
- Underutilized: yes

### `holder_account_total`

Number of distinct investment accounts or funds holding the ISIN on the date

- Field type: `VECTOR`
- Dataset: `fund_holdings_panel` (Global Institutional Fund Holdings)
- Category: Institutions
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 24
- Coverage: 0.2629 (26.29%)
- Value score: Not reported
- Underutilized: yes

### `holding_value_distribution_score`

Concentration of holdings value across accounts, a custom crowding metric

- Field type: `VECTOR`
- Dataset: `fund_holdings_panel` (Global Institutional Fund Holdings)
- Category: Institutions
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 35
- Coverage: 0.2629 (26.29%)
- Value score: Not reported
- Underutilized: yes

### `mean_security_weight`

Average portfolio weight of the security across only the accounts that hold it, measured as a share of each fund’s AUM (see Average Weight in Definitions)

- Field type: `VECTOR`
- Dataset: `fund_holdings_panel` (Global Institutional Fund Holdings)
- Category: Institutions
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 14
- Coverage: 0.2629 (26.29%)
- Value score: Not reported
- Underutilized: yes

### `security_holding_usd_value`

Total USD value of shares held in the ISIN across all accounts

- Field type: `VECTOR`
- Dataset: `fund_holdings_panel` (Global Institutional Fund Holdings)
- Category: Institutions
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 20
- Coverage: 0.2629 (26.29%)
- Value score: Not reported
- Underutilized: yes

### `top_weighted_account_number`

Number of accounts for which the ISIN is a conviction holding (top 30% by portfolio weight)

- Field type: `VECTOR`
- Dataset: `fund_holdings_panel` (Global Institutional Fund Holdings)
- Category: Institutions
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.2629 (26.29%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
